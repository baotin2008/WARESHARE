"""Deadline and outbox processing. No provider call while holding a row lock."""

from django.db import transaction
from datetime import timedelta
from .models import *
from . import core as c, provider, booking, matching


@transaction.atomic
def deadlines(bid):
    b = c.locked(bid)
    if booking.expire(b):
        return
    if b.status in ("CONFIRMED", "IN_STORAGE", "TERMINATED", "CHECKED_OUT"):
        for i in (
            PaymentScheduleItem.objects.select_for_update()
            .filter(booking=b, status__in=["SCHEDULED", "DUE"], due_at__lte=c.now())
            .order_by("pk")
        ):
            if i.status == "SCHEDULED":
                c.change(i, "DUE")
            elif i.due_at < c.now():
                c.change(i, "OVERDUE")
        for i in PaymentScheduleItem.objects.filter(
            booking=b,
            status="OVERDUE",
            due_at__lte=c.now() - timedelta(days=b.parameter_version.overdue_days),
        ):
            if not BusinessEvent.objects.filter(
                object_type="payment_schedule_item", object_id=i.pk, event_type="LATE"
            ).exists():
                c.event(i, "LATE")


def tick():
    LoginAttempt.objects.filter(attempted_at__lte=c.now() - timedelta(minutes=15)).delete()
    for l in SpaceListing.objects.filter(
        status__in=["ACTIVE", "PAUSED"],
        warehouse_id__in=WarehouseDocument.objects.filter(
            status="APPROVED", valid_until__lt=c.today(), document_type="SAFETY"
        ).values("warehouse_id"),
    ):
        if WarehouseDocument.objects.filter(
            warehouse=l.warehouse, status="APPROVED", valid_until__lt=c.today(), document_type="SAFETY"
        ).exists() and not matching.documents(l.warehouse, c.today(), c.today() + timedelta(days=1), []):
            with transaction.atomic():
                l = SpaceListing.objects.select_for_update().get(pk=l.pk)
                if l.status in ("ACTIVE", "PAUSED"):
                    c.change(l, "SUSPENDED", reason="Hết hạn hồ sơ")
    from django.db.models import Q

    due = PaymentScheduleItem.objects.filter(
        status__in=["SCHEDULED", "DUE", "OVERDUE"], due_at__lte=c.now()
    ).values("booking_id")
    for bid in (
        Booking.objects.filter(
            Q(status="REQUESTED", response_deadline__lte=c.now())
            | Q(status="ACCEPTED", hold_deadline__lte=c.now())
            | Q(status__in=["IN_STORAGE", "CONFIRMED", "TERMINATED", "CHECKED_OUT"], pk__in=due)
        )
        .order_by("pk")
        .values_list("pk", flat=True)
    ):
        deadlines(bid)
    provider.dispatch()
    from . import settlement, cases

    cases.dispatch()
    for pk in Booking.objects.filter(
        status__in=["IN_STORAGE", "CHECKED_OUT", "TERMINATED", "CANCELLED"]
    ).values_list("pk", flat=True):
        settlement.evaluate(pk)
    provider.dispatch()
    from . import changes, support

    for a in Amendment.objects.filter(status="AWAITING_SIGNATURES"):
        with transaction.atomic():
            b = c.locked(a.contract.booking_id)
            changes.valid(b, Amendment.objects.get(pk=a.pk))
    for b in Booking.objects.filter(
        status__in=["IN_STORAGE", "TERMINATED", "CONFIRMED"], end_date__lte=c.today()
    ):
        with transaction.atomic():
            b = c.locked(b.pk)
            if (
                b.status in ("IN_STORAGE", "TERMINATED", "CONFIRMED")
                and b.end_date <= c.today()
                and not BusinessEvent.objects.filter(
                    object_type="booking", object_id=b.pk, event_type="RETURN_OVERDUE"
                ).exists()
            ):
                c.event(b, "RETURN_OVERDUE")
            if b.status in ("CONFIRMED", "IN_STORAGE", "TERMINATED") and b.end_date <= c.today():
                for other, shortage in support.conflicts(b):
                    if not BusinessEvent.objects.filter(
                        object_type="booking",
                        object_id=b.pk,
                        event_type="RETURN_CONFLICT",
                        payload__other=other,
                    ).exists():
                        c.event(b, "RETURN_CONFLICT", other=other, shortage=str(shortage))
    for did in DisputeCase.objects.filter(
        status="AWAITING_RESPONSE", response_deadline__lte=c.now()
    ).values_list("pk", flat=True):
        support.remind_dispute(did)
    support.notify()
