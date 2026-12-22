"""FR-048–056, ER-06/08/10. Derive deltas from cumulative net rent."""

from django.db import transaction
from . import core as c, booking as flow, provider, matching
from .models import *


def deposit(b):
    return PaymentScheduleItem.objects.select_for_update().get(booking=b, kind="DEPOSIT")


def available(item):
    ops = FinancialObligation.objects.filter(schedule_item=item)
    held = flow.total(
        DisputeHold.objects.filter(deposit_item=item, status__in=["HELD", "PENDING", "RELEASING"])
    )
    spent = flow.total(
        ops.filter(kind__in=["REFUND", "COMPENSATION"])
        .exclude(status="CANCELLED")
        .exclude(dispute_hold__status__in=["HELD", "PENDING", "RELEASING"])
    )
    n = flow.total(ops.filter(kind="COLLECT", status="SETTLED")) - spent - held
    c.require(n >= 0, "Sai lệch phân bổ cọc.")
    return n


def blocked(item):
    return (
        DisputeBlock.objects.filter(schedule_item=item, cleared_at=None).exists()
        or HandoverSession.objects.filter(
            booking=item.booking, status__in=["DISCREPANCY", "REJECTED_BY_HOST", "ESCALATED"]
        ).exists()
    )


def commission(b, item):
    if blocked(item):
        return
    if b.status != "CANCELLED" and (
        b.status not in ("IN_STORAGE", "TERMINATED", "CHECKED_OUT") or item.period_start > c.today()
    ):
        return
    ops = FinancialObligation.objects.filter(schedule_item=item)
    if ops.filter(status__in=["PENDING", "OPEN"]).exists():
        return
    net = flow.total(ops.filter(kind="COLLECT", status="SETTLED")) - flow.total(
        ops.filter(kind="REFUND", status="SETTLED")
    )
    if net == 0 and not CommissionRecord.objects.filter(schedule_item=item).exists():
        return
    fee = matching.money(net * b.parameter_version.commission_pct / 100)
    record, _ = CommissionRecord.objects.get_or_create(
        schedule_item=item, defaults=dict(status="CALCULATED")
    )
    old = CommissionRevision.objects.filter(commission=record).order_by("-revision_no").first()
    if old and not old.settled_at:
        old.settled_at = c.now()
        old.save()
        record.status = (
            "VOIDED" if not old.net_rent else "ADJUSTED" if old.revision_no > 1 else "SETTLED"
        )
        record.save()
    if old and old.net_rent == net:
        return
    rev = CommissionRevision.objects.create(
        commission=record,
        revision_no=old.revision_no + 1 if old else 1,
        net_rent=net,
        fee=fee,
        host_net=net - fee,
    )
    for who, field in [("HOST", "host_net"), ("FEE", "fee")]:
        delta = getattr(rev, field) - (getattr(old, field) if old else 0)
        if delta:
            op = flow.obligation(
                item, ("PAYOUT_" if delta > 0 else "RECOVER_") + who, abs(delta), rev.pk
            )
            CommissionObligation.objects.create(revision=rev, obligation=op)


@transaction.atomic
def evaluate(bid):
    b = c.locked(bid)
    if b.status not in ("IN_STORAGE", "TERMINATED", "CHECKED_OUT", "CANCELLED"):
        return
    for item in (
        PaymentScheduleItem.objects.select_for_update().filter(booking=b, kind="RENT").order_by("pk")
    ):
        commission(b, item)
    if b.status != "CHECKED_OUT" or c.now() < b.claim_deadline:
        return
    item = deposit(b)
    cases = DisputeCase.objects.filter(booking=b).exclude(status__in=["RESOLVED", "CLOSED"])
    if cases.filter(status="OPENED").exists():
        return
    left = available(item)
    if left:
        flow.refund(
            item, left, "claim-" + str(FinancialObligation.objects.filter(schedule_item=item).count())
        )
        return
    if (
        cases.exists()
        or DisputeHold.objects.filter(dispute__booking=b).exclude(status="RELEASED").exists()
    ):
        return
    ops = FinancialObligation.objects.filter(schedule_item__booking=b)
    if ops.filter(status__in=["OPEN", "PENDING"]).exists():
        return
    for a in PaymentTransaction.objects.filter(obligation__in=ops):
        record = ReconciliationRecord.objects.filter(transaction=a).order_by("-pk").first()
        if a.status == "PENDING" or not record or record.result != "MATCH":
            return
    if CommissionRecord.objects.filter(schedule_item__booking=b, status="CALCULATED").exists():
        return
    c.change(b, "COMPLETED")


@transaction.atomic
def retry(u, oid):
    c.allow(c.capable(u, "finance"))
    b = c.locked(FinancialObligation.objects.get(pk=oid).schedule_item.booking_id)
    op = FinancialObligation.objects.select_for_update().get(pk=oid)
    c.require(
        op.kind != "COLLECT"
        and op.status == "OPEN"
        and PaymentTransaction.objects.filter(obligation=op, status="FAILED").exists()
    )
    c.require(not blocked(op.schedule_item) or op.dispute_hold_id)
    c.event(op, "RETRY", u)
    return provider.start(op)
