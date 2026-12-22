"""FR-001,003,004,006–010,070."""

from django.db import transaction
from .core import *
from .files import upload
from .matching import documents
from .management.commands.seed_demo import grant


@transaction.atomic
def register(account, info, roles):
    require(roles and set(roles) <= {"HOST", "RENTER"})
    account.save()
    org = change(
        Organization(**info, contact_email=account.email), "PENDING_VERIFICATION", account, initial=True
    )
    grant(account, Role.objects.get(code="REP"), org)
    for role in roles:
        OrganizationRole.objects.create(organization=org, role=role, status="REQUESTED")
    return org


@transaction.atomic
def submit_org(u, org, file):
    org = Organization.objects.select_for_update().get(pk=org.pk)
    allow(capable(u, "manage", org))
    require(org.status in ["PENDING_VERIFICATION", "REJECTED"])
    OrganizationDocument.objects.create(
        organization=org, file=upload(file, u), document_type="REGISTRATION", status="PENDING_REVIEW"
    )
    if org.status == "REJECTED":
        change(org, "PENDING_VERIFICATION", u)


@transaction.atomic
def verify(u, org, decision, note):
    allow(capable(u, "verify"))
    org = Organization.objects.select_for_update().get(pk=org.pk)
    if decision == "SUSPENDED":
        require(org.status == "VERIFIED" and note)
    else:
        require(
            (org.status == "PENDING_VERIFICATION" and decision in ("VERIFIED", "REJECTED"))
            or (org.status == "SUSPENDED" and decision == "VERIFIED")
        )
        docs = OrganizationDocument.objects.filter(organization=org, status="PENDING_REVIEW")
        require(
            (docs.exists() or org.status == "SUSPENDED") and (decision == "VERIFIED" or note),
            "Cần hồ sơ hoặc lý do từ chối.",
        )
        docs.update(
            status="APPROVED" if decision == "VERIFIED" else "REJECTED",
            reviewed_by=u,
            reviewed_at=now(),
            review_reason=note,
        )
        if decision == "VERIFIED":
            OrganizationRole.objects.filter(organization=org, status="REQUESTED").update(
                status="APPROVED"
            )
    change(org, decision, u, note)


@transaction.atomic
def publish(u, w, info, groups, services, nearby):
    allow(capable(u, "publish", w.organization) and approved(w.organization, "HOST"))
    require(groups and w.status == "ACTIVE")
    l = SpaceListing(warehouse=w, **info, status="DRAFT")
    l.full_clean()
    change(l, "DRAFT", u, initial=True)
    for g in CargoGroup.objects.all():
        ListingCargoPolicy.objects.create(
            listing=l, cargo_group=g, policy="ACCEPT" if g in groups else "REJECT"
        )
        if g in nearby:
            ListingCargoPolicy.objects.create(listing=l, cargo_group=g, policy="NEARBY")
    for s in services:
        ListingService.objects.create(listing=l, service=s)
    return l


@transaction.atomic
def listing_action(u, lid, cmd, note=""):
    l = SpaceListing.objects.select_for_update().get(pk=lid)
    w = l.warehouse
    admin = cmd in ("APPROVE", "REJECT", "SUSPEND")
    allow(
        capable(u, "verify")
        if admin
        else capable(u, "publish", w.organization) and approved(w.organization, "HOST")
    )
    transitions = {
        "SUBMIT": ("DRAFT", "PENDING_REVIEW"),
        "APPROVE": ("PENDING_REVIEW SUSPENDED", "ACTIVE"),
        "REJECT": ("PENDING_REVIEW", "REJECTED"),
        "PAUSE": ("ACTIVE", "PAUSED"),
        "RESUME": ("PAUSED", "ACTIVE"),
        "SUSPEND": ("ACTIVE PAUSED", "SUSPENDED"),
        "CLOSE": ("ACTIVE PAUSED DRAFT REJECTED", "CLOSED"),
    }
    states, target = transitions[cmd]
    require(l.status in states.split())
    if cmd == "CLOSE":
        require(
            not CapacityReservation.objects.filter(
                booking__listing=l, status__in=["HELD", "COMMITTED"]
            ).exists()
        )
    if admin:
        require(note, "Cần ghi nhận kết quả kiểm tra vùng và hồ sơ.")
        l.reviewed_at, l.review_reason, l.reviewed_by = now(), note, u
        if cmd in ("APPROVE", "REJECT"):
            WarehouseDocument.objects.filter(warehouse=w, status="PENDING_REVIEW").update(
                status="APPROVED" if cmd == "APPROVE" else "REJECTED",
                reviewed_by=u,
                review_reason=note,
                reviewed_at=now(),
            )
    if target == "ACTIVE":
        require(
            approved(w.organization, "HOST")
            and documents(
                w,
                max(today(), l.available_from),
                max(today(), l.available_from) + __import__("datetime").timedelta(days=1),
                [],
            ),
            "X-CERT",
        )
    change(l, target, u, note)


@transaction.atomic
def update_warehouse(u, org, wid, info, attachment=None, until=None, kind="SAFETY"):
    allow(org and capable(u, "publish", org) and approved(org, "HOST"))
    w = Warehouse.objects.select_for_update().get(pk=wid, organization=org)
    listings = list(SpaceListing.objects.select_for_update().filter(warehouse=w).order_by("pk"))
    changed = False
    for k in ("name", "address", "latitude", "longitude", "region_code"):
        if getattr(w, k) != info[k]:
            changed = True
            setattr(w, k, info[k])
    if changed:
        require(
            not CapacityReservation.objects.filter(
                booking__listing__in=listings, status__in=["HELD", "COMMITTED"]
            ).exists(),
            "Không đổi địa điểm khi đang có giao dịch giữ chỗ.",
        )
        w.full_clean()
        w.save()
    if attachment:
        require(until and until >= today() and kind, "Kiểm tra loại và hạn hồ sơ.")
        WarehouseDocument.objects.create(
            warehouse=w,
            file=upload(attachment, u),
            document_type=kind.upper(),
            valid_until=until,
            status="PENDING_REVIEW",
        )
    require(changed or attachment, "Chưa có nội dung thay đổi.")
    event(w, "UPDATED", u)
    for l in listings:
        if l.status in ("ACTIVE", "PAUSED"):
            change(l, "PENDING_REVIEW", u, "Cập nhật hồ sơ kho")


@transaction.atomic
def revise(u, org, lid, values):
    l = SpaceListing.objects.select_for_update().get(pk=lid)
    allow(
        org
        and l.warehouse.organization_id == org.pk
        and capable(u, "publish", org)
        and approved(org, "HOST")
    )
    require(l.status in ("ACTIVE", "PAUSED", "DRAFT", "REJECTED"))
    holds = CapacityReservation.objects.filter(
        booking__listing=l, status__in=["HELD", "COMMITTED"]
    ).exists()
    for k in (
        "daily_rate",
        "deposit_override",
        "zone_description",
        "capacity_m2",
        "available_from",
        "available_to",
        "temp_min",
        "temp_max",
        "min_days",
        "max_days",
    ):
        if k in values and values[k] != getattr(l, k):
            require(
                not holds or k in ("daily_rate", "deposit_override"),
                "Đang có giữ chỗ. Chỉ cho sửa giá và cọc của giao dịch mới.",
            )
            setattr(l, k, values[k])
    l.full_clean()
    l.reviewed_by = l.reviewed_at = l.review_reason = None
    if l.status == "DRAFT":
        l.save()
        event(l, "EDIT", u)
    else:
        change(l, "DRAFT" if l.status == "REJECTED" else "PENDING_REVIEW", u, "Sửa điều khoản")
