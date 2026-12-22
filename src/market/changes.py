"""FR-040–043. Separate consent, reservation and document signatures."""

from datetime import timedelta
from django.db import transaction
from .models import *
from . import core as c, booking as f, matching


@transaction.atomic
def extend(u, bid, end):
    b = c.locked(bid)
    who = c.party(u, b)
    c.require(b.status in ("CONFIRMED", "IN_STORAGE") and end > b.end_date and b.end_date > c.today())
    k = Contract.objects.get(booking=b)
    c.require(
        not Amendment.objects.filter(contract=k, status__in=["DRAFT", "AWAITING_SIGNATURES"]).exists()
    )
    a = Amendment.objects.create(
        contract=k, old_end=b.end_date, proposed_end=end, requested_by=u, status="DRAFT"
    )
    AmendmentConsent.objects.create(amendment=a, party=who, actor=u, decision="ACCEPT")
    c.event(a, "PROPOSED", u)
    return a


@transaction.atomic
def respond(u, aid, agree):
    b = c.locked(Amendment.objects.get(pk=aid).contract.booking_id)
    a = Amendment.objects.select_for_update().get(pk=aid)
    who = c.party(u, b)
    c.allow(a.requested_by != u and not AmendmentConsent.objects.filter(amendment=a, party=who).exists())
    c.require(
        b.status in ("CONFIRMED", "IN_STORAGE") and a.status == "DRAFT" and a.old_end == b.end_date
    )
    AmendmentConsent.objects.create(
        amendment=a, party=who, actor=u, decision="ACCEPT" if agree else "REJECT"
    )
    q = dict(f.need(b), end=str(a.proposed_end))
    if not agree or a.old_end <= c.today() or f.snapshot(b, q, "EXTEND", a):
        return c.change(a, "REJECTED", u)
    a.accepted_at = c.now()
    a.hold_deadline = c.now() + timedelta(hours=b.parameter_version.hold_hours)
    c.change(a, "AWAITING_SIGNATURES", u)
    CapacityReservation.objects.create(
        booking=b,
        amendment=a,
        start_date=b.end_date,
        end_date=a.proposed_end,
        status="HELD",
        hold_until=a.hold_deadline,
    )
    main = AgreementDocument.objects.get(contract=a.contract, amendment=None)
    AgreementDocument.objects.create(contract=a.contract, amendment=a, template=main.template)
    return a


def valid(b, a):
    if a.status != "AWAITING_SIGNATURES":
        return False
    if (
        c.now() >= a.hold_deadline
        or b.status not in ("CONFIRMED", "IN_STORAGE")
        or b.end_date != a.old_end
    ):
        c.change(a, "EXPIRED")
        CapacityReservation.objects.filter(amendment=a, status="HELD").update(
            status="EXPIRED", released_at=c.now()
        )
        return False
    return True


def execute(b, a):
    if not valid(b, a):
        return
    c.require(
        CapacityReservation.objects.filter(booking=b, amendment=a, status="HELD").update(
            status="COMMITTED"
        )
        == 1
    )
    f.schedule(
        b,
        matching.periods(
            a.old_end, a.proposed_end, b.parameter_version.period_days, b.accepted_daily_rate, b.area_m2
        ),
        a,
    )
    a.executed_at = c.now()
    c.change(a, "EXECUTED")
    b.end_date = a.proposed_end
    b.updated_at = c.now()
    b.save()


@transaction.atomic
def propose(u, bid, note):
    b = c.locked(bid)
    who = c.party(u, b)
    c.require(
        note and (b.status == "IN_STORAGE" or b.status == "CONFIRMED" and c.today() >= b.start_date)
    )
    c.require(not BookingChange.objects.filter(booking=b, status="REQUESTED").exists())
    x = BookingChange.objects.create(
        booking=b,
        change_type="TERMINATE" if b.status == "IN_STORAGE" else "CANCEL",
        requested_by=u,
        reason=note,
        status="REQUESTED",
    )
    BookingChangeConsent.objects.create(change=x, actor=u, party=who, decision="ACCEPT")
    c.event(x, "PROPOSED", u)
    return x


@transaction.atomic
def consent(u, pk, agree=True):
    b = c.locked(BookingChange.objects.get(pk=pk).booking_id)
    x = BookingChange.objects.get(pk=pk)
    c.require(
        x.status == "REQUESTED" and not BookingChangeConsent.objects.filter(change=x, actor=u).exists()
    )
    who = c.party(u, b)
    c.allow(not BookingChangeConsent.objects.filter(change=x, party=who).exists())
    BookingChangeConsent.objects.create(
        change=x, actor=u, party=who, decision="ACCEPT" if agree else "REJECT"
    )
    x.status = "APPROVED" if agree else "REJECTED"
    x.decided_at = c.now()
    x.save()
    c.event(x, x.status, u)


@transaction.atomic
def resolve(u, pk):
    c.allow(c.capable(u, "support"))
    b = c.locked(BookingChange.objects.get(pk=pk).booking_id)
    x = BookingChange.objects.get(pk=pk)
    c.require(
        x.status == "APPROVED"
        and BookingChangeConsent.objects.filter(change=x, decision="ACCEPT").count() == 2
    )
    c.require(
        not DisputeCase.objects.filter(booking=b).exclude(status__in=["RESOLVED", "CLOSED"]).exists()
    )
    x.status = "EXECUTED"
    x.save()
    if x.change_type == "CANCEL":
        c.require(b.status == "CONFIRMED")
        return f.void(b, "CANCELLED", u, x.reason)
    c.require(b.status == "IN_STORAGE")
    c.change(b, "TERMINATED", u, x.reason)
    k = Contract.objects.get(booking=b)
    k.ended_at = c.now()
    c.change(k, "TERMINATED", u, x.reason)
    for item in (
        PaymentScheduleItem.objects.select_for_update()
        .filter(booking=b, period_start__gt=c.today())
        .order_by("pk")
    ):
        if item.status == "PAID":
            f.refund(item, item.amount, "term")
        elif item.status in ("DUE", "SCHEDULED", "OVERDUE"):
            FinancialObligation.objects.filter(schedule_item=item, kind="COLLECT", status="OPEN").update(
                status="CANCELLED"
            )
            c.change(item, "CANCELLED", u)
