"""FR-065..075. Versions, moderation, notifications and reporting."""

from django.db import transaction
import hmac
from .provider import mac
from django.db.models import Q, Sum, Count
from datetime import timedelta
from string import Formatter
from . import core as c
from .models import *


@transaction.atomic
def review(u, bid, score, note):
    b = c.locked(bid)
    side = c.party(u, b)
    c.require(b.status == "COMPLETED" and 1 <= score <= 5 and note, "Chỉ đánh giá sau khi hoàn tất.")
    org = b.renter_org if side == "RENTER" else b.listing.warehouse.organization
    c.require(not Review.objects.filter(booking=b, author_org=org).exists())
    r = Review.objects.create(
        booking=b, author_org=org, author=u, score=score, comment=note, status="ACTIVE"
    )
    c.event(r, "REVIEW", u)


@transaction.atomic
def hide(u, pk, note):
    c.allow(c.capable(u, "config"))
    r = Review.objects.select_for_update().get(pk=pk, status="ACTIVE")
    c.require(note)
    r.moderated_by = u
    r.moderation_reason = note
    c.change(r, "HIDDEN", u, note)


def version(u, model):
    c.allow(c.capable(u, "config"))
    latest = model.objects.select_for_update().order_by("-version_no").first()
    return dict(
        created_by=u, version_no=latest.version_no + 1, published_at=c.now(), effective_at=c.now()
    )


@transaction.atomic
def parameters(u, data, weights):
    obj = ParameterVersion(**version(u, ParameterVersion), **data)
    obj.full_clean()
    obj.save()
    c.require(set(weights) == {"BALANCED", "PRICE", "NEAR", "TRUST"})
    for code, row in weights.items():
        p = RankingProfile(parameter_version=obj, code=code, **row)
        p.full_clean()
        p.save()
    c.event(obj, "PUBLISHED", u)


@transaction.atomic
def template(u, body):
    c.require(
        {f for _, f, _, _ in Formatter().parse(body) if f is not None} == {"start", "end", "rate"}
        and all(not spec and not conv for _, _, spec, conv in Formatter().parse(body)),
        "Cần {start}, {end}, {rate}.",
    )
    t = ContractTemplate.objects.create(**version(u, ContractTemplate), body=body)
    c.event(t, "PUBLISHED", u)


@transaction.atomic
def matrix(u, pairs):
    v = CompatibilityVersion.objects.create(**version(u, CompatibilityVersion))
    ids = list(CargoGroup.objects.order_by("id").values_list("pk", flat=True))
    c.require(len(ids) == 4 and set(pairs) == {(i, j) for i in ids for j in ids if i <= j})
    for (i, j), ok in pairs.items():
        c.require(type(ok) == bool and (i != j or ok))
        CompatibilityRule.objects.create(version=v, group_a_id=i, group_b_id=j, compatible=ok)
    c.event(v, "PUBLISHED", u)


def metrics(books):
    responses = StatusChangeLog.objects.filter(
        event__object_type="booking",
        event__object_id__in=books.values("pk"),
        old_status="REQUESTED",
        new_status__in=["ACCEPTED", "REJECTED"],
        event__actor__isnull=False,
    )
    times = dict(books.values_list("pk", "requested_at"))
    hours = [
        (at - times[bid]).total_seconds() / 3600
        for bid, at in responses.values_list("event__object_id", "event__occurred_at")
        if bid in times
    ]
    n = len(times)
    disputes = DisputeCase.objects.filter(booking__in=books)

    def ratio(k):
        return round(100 * k / n, 1) if n else None

    return dict(
        bookings=n,
        cases=disputes.count(),
        response_rate=ratio(len(hours)),
        accept_rate=ratio(responses.filter(new_status="ACCEPTED").count()),
        response_time=round(sum(hours) / len(hours), 2) if hours else None,
        case_rate=ratio(disputes.values("booking").distinct().count()),
    )


def report(u, filters=None):
    from datetime import date

    c.allow(c.capable(u, "report"))
    filters = filters or {}
    books = Booking.objects.all()
    if filters.get("from"):
        books = books.filter(requested_at__date__gte=date.fromisoformat(filters["from"]))
    if filters.get("to"):
        books = books.filter(requested_at__date__lte=date.fromisoformat(filters["to"]))
    if filters.get("state"):
        books = books.filter(status=filters["state"])
    if filters.get("org"):
        oid = int(filters["org"])
        books = books.filter(Q(renter_org_id=oid) | Q(listing__warehouse__organization_id=oid))
    fees = FinancialObligation.objects.filter(
        schedule_item__booking__in=books, kind__in=["PAYOUT_FEE", "RECOVER_FEE"]
    )

    def amount(kind):
        return fees.filter(kind=kind, status="SETTLED").aggregate(v=Sum("amount"))["v"] or 0

    return dict(
        metrics(books),
        income=amount("PAYOUT_FEE") - amount("RECOVER_FEE"),
        pending=fees.filter(status__in=["OPEN", "PENDING"]).count(),
    )


def recipients(e):
    if e.object_type == "booking":
        bid = e.object_id
    elif e.object_type in (
        "payment_schedule_item",
        "handover_session",
        "dispute_case",
        "incident",
        "contract",
    ):
        cls = next(
            m
            for m in [PaymentScheduleItem, HandoverSession, DisputeCase, Incident, Contract]
            if m._meta.db_table == e.object_type
        )
        bid = cls.objects.get(pk=e.object_id).booking_id
    elif e.object_type in ("organization", "space_listing"):
        oid = (
            e.object_id
            if e.object_type == "organization"
            else SpaceListing.objects.get(pk=e.object_id).warehouse.organization_id
        )
        return [
            m.user_id
            for m in Membership.objects.filter(organization_id=oid, status="ACTIVE").select_related(
                "user", "organization"
            )
            if c.capable(m.user, "manage", m.organization)
        ]
    else:
        links = {
            Amendment: "contract__booking_id",
            BookingChange: "booking_id",
            SignatureEvent: "document__contract__booking_id",
            PaymentTransaction: "obligation__schedule_item__booking_id",
            FinancialObligation: "schedule_item__booking_id",
            HandoverRevision: "session__booking_id",
        }
        for cls, link in links.items():
            if e.object_type == cls._meta.db_table:
                bid = cls.objects.values_list(link, flat=True).get(pk=e.object_id)
                break
        else:
            return []
    b = Booking.objects.get(pk=bid)
    if e.event_type == "RETURN_FOLLOWUP":
        return []
    if e.event_type in ("RETURN_OVERDUE", "LATE", "RETURN_CONFLICT", "RESPONSE_OVERDUE"):
        extra = list(PlatformRole.objects.filter(role__code="SUPPORT").values_list("user_id", flat=True))
    else:
        extra = []
    return extra + [
        m.user_id
        for m in Membership.objects.filter(
            organization__in=[b.renter_org, b.listing.warehouse.organization], status="ACTIVE"
        ).select_related("user", "organization")
        if c.capable(m.user, "trade", m.organization)
        or e.object_type == "handover_session"
        and c.capable(m.user, "handover", m.organization)
    ]


def notify():
    for pk in BusinessEvent.objects.filter(processed_at=None).values_list("pk", flat=True):
        with transaction.atomic():
            e = BusinessEvent.objects.select_for_update().get(pk=pk)
            if e.processed_at:
                continue
            for uid in recipients(e):
                n, _ = Notification.objects.get_or_create(
                    event=e,
                    recipient_id=uid,
                    defaults={
                        "title": f"{e.object_type} #{e.object_id}",
                        "body": e.payload.get("status", e.event_type),
                    },
                )
                for channel in ("EMAIL", "SMS"):
                    DeliveryAttempt.objects.get_or_create(
                        notification=n,
                        channel=channel,
                        attempt_no=1,
                        defaults=dict(request_key=f"{n.pk}-{channel}", status="PENDING"),
                    )
            e.processed_at = c.now()
            e.attempts += 1
            e.save()

    for a in DeliveryAttempt.objects.filter(status="PENDING"):
        result = mock_gateway(a.request_key, a.channel)
        with transaction.atomic():
            a = DeliveryAttempt.objects.select_for_update().get(pk=a.pk)
            if a.status != "PENDING" or result is None:
                continue
            data, signature = result
            if not isinstance(signature, str) or not hmac.compare_digest(signature, mac(data)):
                continue
            if (
                data.get("key") != a.request_key
                or data.get("channel") != a.channel
                or data.get("ref") != "SIM-" + a.request_key
                or type(data.get("success")) is not bool
            ):
                continue
            result = data
            a.gateway_ref = result["ref"]
            a.status = "SUCCEEDED" if result["success"] else "FAILED"
            a.save()
            if (
                a.status == "FAILED"
                and a.attempt_no < c.current(ParameterVersion).notification_max_attempts
            ):
                DeliveryAttempt.objects.create(
                    notification=a.notification,
                    channel=a.channel,
                    attempt_no=a.attempt_no + 1,
                    request_key=f"{a.notification_id}-{a.channel}-{a.attempt_no + 1}",
                    status="PENDING",
                )


def mock_gateway(key, channel, success=True):
    data = {"key": key, "ref": "SIM-" + key, "channel": channel, "success": success}
    return data, mac(data)


@transaction.atomic
def staff(u, org, email, enabled):
    from identity.models import User
    from .management.commands.seed_demo import grant

    c.allow(c.capable(u, "manage", org) and c.approved(org, "HOST"))
    target = User.objects.get(email=email.lower(), is_active=True)
    c.require(not c.capable(target, "manage", org))
    role = Role.objects.get(code="STAFF")
    grant(target, role, org)
    member = Membership.objects.select_for_update().get(organization=org, user=target)
    member.status = "ACTIVE" if enabled else "REVOKED"
    member.save()
    c.event(member, "STAFF", u, status=member.status)


def conflicts(b):
    """FR-047. Calculate overcapacity only where a second actual booking overlaps."""
    from .matching import occupancy

    rows = []
    if b.status not in ("CONFIRMED", "IN_STORAGE", "TERMINATED") or b.end_date > c.today():
        return rows
    slots = (
        CapacityReservation.objects.filter(booking__listing=b.listing, end_date__gt=c.today())
        .exclude(booking=b)
        .filter(Q(status="COMMITTED") | Q(status="HELD", hold_until__gt=c.now()))
    )
    for r in slots.order_by("booking_id", "start_date"):
        free, _ = occupancy(b.listing, max(c.today(), r.start_date), r.end_date)
        if free < 0:
            rows.append((r.booking_id, -free))
    return rows


@transaction.atomic
def follow_up(u, bid, note):
    c.allow(c.capable(u, "support"))
    b = c.locked(bid)
    c.require(
        b.status in ("CONFIRMED", "IN_STORAGE", "TERMINATED")
        and b.end_date <= c.today()
        and 0 < len(note.strip()) <= 1000
    )
    c.event(b, "RETURN_FOLLOWUP", u, note=note.strip())


@transaction.atomic
def remind_dispute(did):
    from .cases import lock_case

    _, d = lock_case(did)
    if d.status == "AWAITING_RESPONSE" and d.response_deadline and d.response_deadline <= c.now():
        if not BusinessEvent.objects.filter(
            object_type="dispute_case", object_id=d.pk, event_type="RESPONSE_OVERDUE"
        ).exists():
            c.event(d, "RESPONSE_OVERDUE")
