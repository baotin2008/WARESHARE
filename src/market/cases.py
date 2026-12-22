"""FR-057–064. Evidence, limited holds and bilateral mediation."""

from datetime import timedelta
from uuid import uuid4
from django.db import transaction
from .models import *
from . import core as c, files, settlement as s, booking, provider


def window(b):
    return (
        b.status in ("CONFIRMED", "IN_STORAGE", "TERMINATED")
        or b.status == "CHECKED_OUT"
        and c.now() < b.claim_deadline
    )


@transaction.atomic
def incident(u, bid, note, attachment=None):
    b = c.locked(bid)
    c.party(u, b)
    c.require(note and b.confirmed_at)
    i = Incident.objects.create(
        booking=b,
        reported_by=u,
        description=note,
        category="GENERAL",
        status="OPENED",
        outside_claim=not window(b),
    )
    if attachment:
        IncidentEvidence.objects.create(incident=i, file=files.upload(attachment, u))
    c.event(i, "INCIDENT", u)
    return i


@transaction.atomic
def dispute(u, bid, note, amount, attachment=None, item=None, source=None, session=None):
    b = c.locked(bid)
    c.party(u, b)
    c.require(window(b) and note and amount >= 0, "Ngoài hạn khiếu nại hoặc thiếu căn cứ.")
    if source:
        c.require(source.booking_id == b.pk and not source.outside_claim)
    if session:
        c.require(session.booking_id == b.pk)
    if item:
        c.require(item.booking_id == b.pk and item.kind == "RENT")
    dep = s.deposit(b)
    d = c.change(
        DisputeCase(
            booking=b,
            opened_by=u,
            incident=source,
            handover_session=session,
            reason=note,
            claim_amount=amount,
            opened_at=c.now(),
        ),
        "OPENED",
        u,
        initial=True,
    )
    if attachment:
        DisputeEvidence.objects.create(dispute=d, file=files.upload(attachment, u))
    for i in {dep, item} - {None}:
        DisputeBlock.objects.create(dispute=d, schedule_item=i)
    return d


def lock_case(pk):
    b = c.locked(DisputeCase.objects.get(pk=pk).booking_id)
    return b, DisputeCase.objects.select_for_update().get(pk=pk, booking=b)


@transaction.atomic
def message(u, did, body, attachment=None):
    b, d = lock_case(did)
    if not c.capable(u, "support"):
        c.party(u, b)
    c.require(body and d.status not in ("RESOLVED", "CLOSED"))
    DisputeMessage.objects.create(dispute=d, author=u, body=body)
    if attachment:
        DisputeEvidence.objects.create(dispute=d, file=files.upload(attachment, u))
    c.event(d, "MESSAGE", u)


@transaction.atomic
def assign(u, did, note):
    c.allow(c.capable(u, "support"))
    b, d = lock_case(did)
    c.require(d.status == "OPENED" and note.strip())
    c.require(
        not d.claim_amount
        or DisputeEvidence.objects.filter(dispute=d).exists()
        or IncidentEvidence.objects.filter(incident_id=d.incident_id).exists(),
        "Cần bằng chứng.",
    )
    dep = s.deposit(b)
    d.support_user = u
    d.response_deadline = c.now() + timedelta(hours=b.parameter_version.dispute_hours)
    c.change(d, "UNDER_REVIEW", u, note)
    amount = min(d.claim_amount, s.available(dep))
    if amount:
        hold = DisputeHold.objects.create(dispute=d, deposit_item=dep, amount=amount, status="PENDING")
        HoldOperation.objects.create(
            hold=hold, operation_key=uuid4().hex, kind="HOLD", status="PENDING", amount=amount
        )
    c.change(d, "AWAITING_RESPONSE", u, note)


@transaction.atomic
def mediate(u, did, amount, note):
    b, d = lock_case(did)
    c.allow(c.capable(u, "support") and d.support_user == u)
    c.require(d.status in ("AWAITING_RESPONSE", "MEDIATION") and note.strip())
    hold = DisputeHold.objects.filter(dispute=d).first()
    c.require(not hold or hold.status == "HELD")
    total = hold.amount if hold else 0
    c.require(0 <= amount <= total, "Phân bổ vượt khoản giữ.")
    if d.status != "MEDIATION":
        c.change(d, "MEDIATION", u, note)
    return MediationResult.objects.create(
        dispute=d,
        proposed_by=u,
        basis="AGREEMENT",
        allocation_host=amount,
        allocation_renter=total - amount,
        note=note,
    )


@transaction.atomic
def consent(u, rid):
    result = MediationResult.objects.get(pk=rid)
    b, d = lock_case(result.dispute_id)
    side = c.party(u, b)
    c.require(
        result.basis == "AGREEMENT"
        and d.status == "MEDIATION"
        and result == MediationResult.objects.filter(dispute=d).last()
    )
    votes = MediationConsent.objects.filter(result=result)
    c.require(not votes.filter(actor=u).exists() and not votes.filter(party=side).exists())
    MediationConsent.objects.create(result=result, actor=u, party=side, accepted=True)
    if votes.count() != 2:
        return
    finish(d, result, u)


@transaction.atomic
def received(pk, data, sig):
    b, d = lock_case(HoldOperation.objects.get(pk=pk).hold.dispute_id)
    dep = s.deposit(b)
    op = HoldOperation.objects.select_for_update().get(pk=pk)
    c.require(provider.verify(op, data, sig))
    if op.status != "PENDING":
        return
    hold = op.hold
    c.require(hold.deposit_item == dep and hold.dispute == d)
    op.resolved_at = c.now()
    op.psp_ref = data["ref"]
    op.status = "SUCCEEDED" if data["success"] else "FAILED"
    op.save()
    if not data["success"]:
        c.event(hold, "HOLD_FAILED")
        return
    if op.kind == "HOLD":
        hold.status = "HELD"
        hold.save()
        return
    result = op.result
    c.require(result.dispute == d)
    if result.basis == "WITHDRAWAL":
        hold.status = "RELEASED"
        hold.save()
        return complete(d, result.proposed_by, result.basis)
    c.require(d.status == "RESOLVED")
    for kind, amt in (("REFUND", result.allocation_renter), ("COMPENSATION", result.allocation_host)):
        if amt:
            provider.start(booking.obligation(dep, kind, amt, "hold-" + str(hold.pk), hold))


def dispatch():
    for op in HoldOperation.objects.filter(status="PENDING"):
        received(op.pk, *provider.simulate(op))
    for h in DisputeHold.objects.filter(status="RELEASING"):
        with transaction.atomic():
            lock_case(h.dispute_id)
            ops = FinancialObligation.objects.filter(dispute_hold=h, status="SETTLED")
            if booking.total(ops) == h.amount:
                h.status = "RELEASED"
                h.save()


@transaction.atomic
def escalate(u, did, note):
    b, d = lock_case(did)
    c.allow(c.capable(u, "support") and d.support_user == u)
    c.require(
        note
        and d.status == "MEDIATION"
        and not DisputeHold.objects.filter(dispute=d, status="RELEASING").exists()
    )
    c.change(d, "ESCALATED_EXTERNALLY", u, note)


@transaction.atomic
def close(u, iid, note):
    c.allow(c.capable(u, "support"))
    i = Incident.objects.select_for_update().get(pk=iid, status="OPENED")
    c.require(note)
    i.resolution_note = note
    c.change(i, "CLOSED", u, note)


def finish(d, result, u):
    hold = DisputeHold.objects.filter(dispute=d).first()
    if hold:
        c.require(hold.status == "HELD")
        hold.status = "RELEASING"
        hold.save()
        HoldOperation.objects.create(
            hold=hold,
            operation_key=uuid4().hex,
            kind="RELEASE",
            result=result,
            status="PENDING",
            amount=hold.amount,
        )
        if result.basis == "WITHDRAWAL":
            return
    complete(d, u, result.basis)


def complete(d, u, basis):
    d.closed_at = c.now()
    c.change(d, "CLOSED" if basis == "WITHDRAWAL" else "RESOLVED", u, basis)
    DisputeBlock.objects.filter(dispute=d).update(cleared_at=c.now())


@transaction.atomic
def withdraw(u, did, note):
    b, d = lock_case(did)
    c.party(u, b)
    c.allow(u == d.opened_by)
    c.require(note and d.status in ("OPENED", "AWAITING_RESPONSE", "MEDIATION"))
    result = MediationResult.objects.create(
        dispute=d, proposed_by=u, basis="WITHDRAWAL", allocation_host=0, allocation_renter=0, note=note
    )
    finish(d, result, u)


@transaction.atomic
def external(u, did, amount, note, file):
    b, d = lock_case(did)
    c.allow(c.capable(u, "support") and d.support_user == u)
    hold = DisputeHold.objects.filter(dispute=d).first()
    total = hold.amount if hold else 0
    c.require(
        d.status == "ESCALATED_EXTERNALLY"
        and note
        and file
        and 0 <= amount <= total
        and (not hold or hold.status == "HELD")
    )
    result = MediationResult.objects.create(
        dispute=d,
        proposed_by=u,
        basis="EXTERNAL",
        allocation_host=amount,
        allocation_renter=total - amount,
        note=note,
        decision_file=files.upload(file, u),
    )
    finish(d, result, u)


@transaction.atomic
def retry(u, pk):
    c.allow(c.capable(u, "finance"))
    old = HoldOperation.objects.get(pk=pk)
    b, d = lock_case(old.hold.dispute_id)
    dep = s.deposit(b)
    hold = DisputeHold.objects.select_for_update().get(pk=old.hold_id, dispute=d, deposit_item=dep)
    last = HoldOperation.objects.filter(hold=hold, kind=old.kind).last()
    c.require(
        last.pk == pk
        and last.status == "FAILED"
        and hold.status == ("PENDING" if last.kind == "HOLD" else "RELEASING")
    )
    new = HoldOperation.objects.create(
        hold=hold,
        operation_key=uuid4().hex,
        kind=last.kind,
        result=last.result,
        status="PENDING",
        amount=hold.amount,
    )
    c.event(new, "RETRY", u, previous=pk)
