"""IC-01/02/06. Shared permission, lock order, audit and outbox primitives."""

from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone
from django.db import connection
from uuid import uuid4
from .models import *


def now():
    return timezone.now()


def today():
    return timezone.localdate(now())


def require(value, message="Trạng thái không cho phép thao tác này."):
    if not value:
        raise ValidationError(message)


def allow(value):
    if not value:
        raise PermissionDenied


def capable(user, code, org=None):
    if not user.is_authenticated or not user.is_active:
        return False
    roles = RolePermission.objects.filter(
        permission__code=code, role__scope="ORGANIZATION" if org else "PLATFORM"
    ).values("role_id")
    if org:
        return MembershipRole.objects.filter(
            membership__organization=org,
            membership__user=user,
            membership__status="ACTIVE",
            role_id__in=roles,
        ).exists()
    return PlatformRole.objects.filter(user=user, role_id__in=roles).exists()


def approved(org, side):
    return (
        org.status == "VERIFIED"
        and OrganizationRole.objects.filter(organization=org, role=side, status="APPROVED").exists()
    )


def party(user, b, perm="trade", side=None):
    candidates = {"HOST": b.listing.warehouse.organization, "RENTER": b.renter_org}
    sides = [k for k, o in candidates.items() if (side is None or k == side) and capable(user, perm, o)]
    allow(len(sides) == 1)
    return sides[0]


def current(model):
    v = (
        model.objects.filter(published_at__lte=now(), effective_at__lte=now())
        .order_by("-effective_at")
        .first()
    )
    require(v, "Chưa có cấu hình đã công bố.")
    return v


def locked(bid):
    assert connection.in_atomic_block
    lid = Booking.objects.values_list("listing_id", flat=True).get(pk=bid)
    listing = SpaceListing.objects.select_for_update().get(pk=lid)
    b = Booking.objects.select_for_update().get(pk=bid)
    require(b.listing_id == listing.pk)
    b.listing = listing
    return b


def event(obj, name, actor=None, **payload):
    assert connection.in_atomic_block
    return BusinessEvent.objects.create(
        event_key=uuid4().hex,
        object_type=obj._meta.db_table,
        object_id=obj.pk,
        event_type=name,
        actor=actor,
        occurred_at=now(),
        payload=payload,
    )


def change(obj, status, actor=None, reason="", initial=False):
    if isinstance(obj, Booking):
        obj.updated_at = now()
    old = None if initial else obj.status
    require(old != status)
    obj.status = status
    obj.save()
    e = event(obj, "STATUS", actor, status=status)
    StatusChangeLog.objects.create(event=e, old_status=old, new_status=status, reason=reason)
    return obj
