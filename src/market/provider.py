"""FR-025,029–031,050–054. In-process SIMULATION adapter with authenticated receipts."""

import json, hmac
from uuid import uuid4
from django.conf import settings
from django.db import transaction
from . import core as c, booking as flow, files
from .models import *


def mac(data):
    return hmac.digest(
        settings.SECRET_KEY.encode(),
        json.dumps(data, sort_keys=True, separators=(",", ":")).encode(),
        "sha256",
    ).hex()


def expected(a):
    if isinstance(a, SignatureEvent):
        return dict(
            key=a.request_key,
            kind="SIGN",
            recipient=a.party,
            document=a.document_id,
            sha256=a.document.draft_file.sha256,
        )
    if isinstance(a, HoldOperation):
        return dict(key=a.operation_key, kind=a.kind, amount=a.amount, recipient=a.hold_id)
    o = a.obligation
    b = o.schedule_item.booking
    recipient = {
        "COLLECT": b.renter_org_id,
        "REFUND": b.renter_org_id,
        "PAYOUT_FEE": "PLATFORM",
        "RECOVER_FEE": "PLATFORM",
    }.get(o.kind, b.listing.warehouse.organization_id)
    return dict(key=a.request_key, kind=o.kind, recipient=recipient, amount=o.amount)


def simulate(a, success=True, **changes):
    data = expected(a)
    data.update(ref="SIM-" + data["key"], success=success)
    data.update(changes)
    return data, mac(data)


def verify(a, data, sig):
    c.allow(isinstance(sig, str) and hmac.compare_digest(sig, mac(data)))
    match = expected(a)
    c.require(
        type(data.get("success")) is bool
        and data.get("ref") == "SIM-" + match["key"]
        and all(data.get(k) == v for k, v in match.items() if k != "amount"),
        "Sai mã hoặc bên nhận.",
    )
    return "amount" not in match or type(data.get("amount")) is int and data["amount"] == match["amount"]


@transaction.atomic
def sign(u, did):
    doc = AgreementDocument.objects.get(pk=did)
    b = c.locked(doc.contract.booking_id)
    side = c.party(u, b, "sign")
    if flow.expire(b):
        return
    doc = AgreementDocument.objects.select_for_update().get(pk=did)
    if doc.amendment_id:
        from .changes import valid

        if not valid(b, doc.amendment):
            return
    else:
        c.require(b.status == "ACCEPTED" and doc.contract.status == "AWAITING_SIGNATURES")
    c.require(doc.draft_file_id, "Đang tạo PDF.")
    files.read(doc.draft_file)
    active = SignatureEvent.objects.filter(document=doc, status__in=["PENDING", "SUCCEEDED"])
    c.require(not active.filter(signer=u).exclude(party=side).exists())
    prior = active.filter(party=side).first()
    if prior:
        return prior
    a = SignatureEvent.objects.create(
        document=doc, party=side, signer=u, status="PENDING", request_key=uuid4().hex
    )
    c.event(a, "SIGN", u)
    return a


@transaction.atomic
def signed(aid, data, sig):
    a = SignatureEvent.objects.get(pk=aid)
    b = c.locked(a.document.contract.booking_id)
    doc = AgreementDocument.objects.select_for_update().get(pk=a.document_id)
    a = SignatureEvent.objects.select_for_update().get(pk=aid)
    verify(a, data, sig)
    if a.status != "PENDING":
        return
    files.read(doc.draft_file)
    a.provider_event_ref = data["ref"]
    a.status = "SUCCEEDED" if data["success"] else "FAILED"
    a.occurred_at = c.now()
    a.save()
    c.event(a, a.status)
    flow.expire(b)
    if (
        SignatureEvent.objects.filter(document=doc, status="SUCCEEDED")
        .values("signer_id")
        .distinct()
        .count()
        == 2
    ):
        doc.signed_file = flow.pdf(doc, True)
        doc.provider_ref = data["ref"]
        doc.save()
        if doc.amendment_id:
            from .changes import execute

            execute(b, doc.amendment)
        elif b.status == "ACCEPTED" and not flow.expire(b):
            c.change(doc.contract, "FULLY_EXECUTED")


def start(op):
    if op.status == "PENDING":
        return PaymentTransaction.objects.get(obligation=op, status="PENDING")
    c.require(op.status == "OPEN")
    op.status = "PENDING"
    op.save()
    a = PaymentTransaction.objects.create(
        obligation=op,
        attempt_no=PaymentTransaction.objects.filter(obligation=op).count() + 1,
        status="PENDING",
        request_key=uuid4().hex,
    )
    c.event(a, "TRANSFER")
    return a


@transaction.atomic
def collect(u, iid):
    b = c.locked(PaymentScheduleItem.objects.get(pk=iid).booking_id)
    c.party(u, b, side="RENTER")
    if flow.expire(b):
        return
    item = PaymentScheduleItem.objects.select_for_update().get(pk=iid)
    c.require(item.status in ("DUE", "OVERDUE"))
    if item.sequence_no == 1:
        c.require(b.status == "ACCEPTED" and Contract.objects.get(booking=b).status == "FULLY_EXECUTED")
        files.read(AgreementDocument.objects.get(contract__booking=b, amendment=None).signed_file)
    else:
        c.require(b.status in ("CONFIRMED", "IN_STORAGE", "TERMINATED", "CHECKED_OUT"))
    return start(FinancialObligation.objects.select_for_update().get(schedule_item=item, kind="COLLECT"))


def confirm(b):
    if b.status != "ACCEPTED" or flow.expire(b):
        return
    k = Contract.objects.get(booking=b)
    if (
        k.status == "FULLY_EXECUTED"
        and PaymentScheduleItem.objects.filter(booking=b, sequence_no=1, status="PAID").count() == 2
    ):
        d = AgreementDocument.objects.get(contract=k, amendment=None)
        files.read(d.signed_file)
        c.require(SignatureEvent.objects.filter(document=d, status="SUCCEEDED").count() == 2)
        if flow.expire(b):
            return
        k.activated_at = b.confirmed_at = c.now()
        c.change(k, "ACTIVE")
        c.change(b, "CONFIRMED")
        CapacityReservation.objects.filter(booking=b, amendment=None, status="HELD").update(
            status="COMMITTED"
        )


@transaction.atomic
def paid(aid, data, sig):
    a = PaymentTransaction.objects.get(pk=aid)
    b = c.locked(a.obligation.schedule_item.booking_id)
    c.allow(isinstance(sig, str) and hmac.compare_digest(sig, mac(data)))
    flow.expire(b)
    item = PaymentScheduleItem.objects.select_for_update().get(pk=a.obligation.schedule_item_id)
    op = FinancialObligation.objects.select_for_update().get(pk=a.obligation_id)
    a = PaymentTransaction.objects.select_for_update().get(pk=aid)
    ok = verify(a, data, sig)
    if a.status != "PENDING":
        return
    if not ok:
        c.require(type(data.get("amount")) is int and data["amount"] >= 0, "Sai định dạng số tiền.")
        ReconciliationRecord.objects.get_or_create(
            transaction=a,
            result="MISMATCH",
            observed_amount=data.get("amount"),
            observed_status="INVALID",
        )
        return
    a.sent_at = a.sent_at or c.now()
    a.resolved_at = c.now()
    a.psp_ref = data["ref"]
    a.status = "SUCCEEDED" if data["success"] else "FAILED"
    a.actual_amount = data["amount"] if data["success"] else 0
    a.save()
    ReconciliationRecord.objects.create(
        transaction=a, observed_amount=a.actual_amount, observed_status=a.status, result="MATCH"
    )
    op.status = (
        "SETTLED"
        if data["success"]
        else ("CANCELLED" if item.status == "CANCELLED" and op.kind == "COLLECT" else "OPEN")
    )
    op.save()
    c.event(a, a.status)
    if not data["success"]:
        return
    if op.kind == "COLLECT":
        late = item.status == "CANCELLED" or b.status in ("CANCELLED", "EXPIRED")
        c.change(item, "PAID", reason="Thu muộn, hoàn toàn bộ" if late else "PSP SIMULATION")
        if late:
            flow.refund(item, item.amount, "late")
        else:
            confirm(b)
    elif op.kind == "REFUND":
        n = flow.total(
            FinancialObligation.objects.filter(schedule_item=item, kind="REFUND", status="SETTLED")
        )
        status = "REFUNDED" if n == item.amount else "PARTIALLY_REFUNDED"
        if item.status != status:
            c.change(item, status)


def dispatch():
    from django.core.exceptions import ValidationError
    import logging

    log = logging.getLogger(__name__)

    def deliver(a, fn):
        try:
            fn(a.pk, *simulate(a))
        except (ValidationError, OSError):
            log.warning("Pending %s #%s needs reconciliation", a._meta.db_table, a.pk)

    for doc in AgreementDocument.objects.filter(draft_file=None):
        flow.draft(doc.pk)
    for a in SignatureEvent.objects.filter(status="PENDING"):
        deliver(a, signed)
    for op in FinancialObligation.objects.filter(status="OPEN", dispute_hold=None).exclude(
        kind="COLLECT"
    ):
        with transaction.atomic():
            b = c.locked(op.schedule_item.booking_id)
            item = PaymentScheduleItem.objects.select_for_update().get(pk=op.schedule_item_id)
            op = FinancialObligation.objects.select_for_update().get(pk=op.pk)
            if (
                op.kind in ("PAYOUT_FEE", "PAYOUT_HOST")
                and HandoverSession.objects.filter(
                    booking=b, status__in=["DISCREPANCY", "ESCALATED", "REJECTED_BY_HOST"]
                ).exists()
            ):
                continue
            if (
                op.status == "OPEN"
                and (
                    op.business_key.startswith(f"{item.pk}:REFUND:claim-")
                    and not DisputeCase.objects.filter(booking=b, status="OPENED").exists()
                    or not DisputeBlock.objects.filter(schedule_item=item, cleared_at=None).exists()
                )
                and not PaymentTransaction.objects.filter(obligation=op).exists()
            ):
                start(op)
    for a in PaymentTransaction.objects.filter(status="PENDING"):
        if not ReconciliationRecord.objects.filter(transaction=a, result="MISMATCH").exists():
            deliver(a, paid)


def reconcile(u, tid):
    """Re-query the mock by the original key. No amount or outcome is supplied by the operator."""
    c.allow(c.capable(u, "finance"))
    a = PaymentTransaction.objects.get(pk=tid)
    c.require(a.status == "PENDING")
    receipt = simulate(a)
    with transaction.atomic():
        paid(tid, *receipt)
        a.refresh_from_db()
        c.require(a.status != "PENDING")
        ReconciliationRecord.objects.create(
            transaction=a,
            finance_user=u,
            observed_amount=a.actual_amount,
            observed_status=a.status,
            result="MATCH",
            note="PSP SIMULATION",
        )
        c.event(a, "RECONCILED", u)
