"""SIMULATION: deterministic identities, no embedded passwords, no resets."""

import os
from datetime import timedelta
from itertools import combinations_with_replacement
from django.db import transaction
from django.core.management.base import BaseCommand, CommandError
from identity.models import User
from market.core import *
from market.files import store


def grant(user, role, org=None):
    if org:
        mem, _ = Membership.objects.get_or_create(
            user=user, organization=org, defaults={"status": "ACTIVE"}
        )
        MembershipRole.objects.get_or_create(membership=mem, role=role)
    else:
        PlatformRole.objects.get_or_create(user=user, role=role)


@transaction.atomic
def seed(password):
    if User.objects.filter(email="admin@demo.invalid").exists():
        return
    roles = {}
    for key, names in dict(
        REP="manage publish trade sign handover",
        STAFF="handover",
        ADMIN="verify config audit report",
        FINANCE="finance report",
        SUPPORT="support",
    ).items():
        role = roles[key] = Role.objects.create(
            scope="ORGANIZATION" if key in ("REP", "STAFF") else "PLATFORM", code=key, description=key
        )
        for name in names.split():
            p, _ = Permission.objects.get_or_create(code=name, defaults={"description": name})
            RolePermission.objects.create(permission=p, role=role)
    users = {}
    for key in ["admin", "finance", "support", "host", "renter", "staff", "other"]:
        u = users[key] = User.objects.create_user(
            email=key + "@demo.invalid", full_name="Demo " + key.title(), password=password
        )
        if key.upper() in roles and key != "staff":
            grant(u, roles[key.upper()])
    admin = users["admin"]
    for key in ["host", "renter", "other"]:
        org = change(
            Organization(
                enterprise_code="DEMO-" + key.upper(),
                legal_name="SIMULATION · " + key.title(),
                address="TP. Hồ Chí Minh",
                representative_name=users[key].full_name,
                contact_email=users[key].email,
            ),
            "VERIFIED",
            admin,
            initial=True,
        )
        grant(users[key], roles["REP"], org)
        OrganizationRole.objects.create(
            organization=org, role="HOST" if key == "host" else "RENTER", status="APPROVED"
        )
        if key == "host":
            host = org
            grant(users["staff"], roles["STAFF"], org)
    base = dict(version_no=1, effective_at=now(), published_at=now(), created_by=admin)
    v = ParameterVersion.objects.create(
        **base,
        response_hours=48,
        hold_hours=24,
        qr_hours=24,
        claim_hours=48,
        overdue_days=3,
        photo_min=3,
        commission_pct=10,
        cancel_days_1=7,
        cancel_days_2=3,
        cancel_pct_1=0,
        cancel_pct_2=20,
        cancel_pct_3=50,
        review_min=3,
        dispute_hours=48,
        period_days=30,
        retention_days=365,
        notification_max_attempts=3,
    )
    for code, weights in dict(
        BALANCED=(30, 25, 10, 10, 25),
        PRICE=(50, 15, 10, 10, 15),
        NEAR=(15, 50, 10, 10, 15),
        TRUST=(15, 15, 10, 10, 50),
    ).items():
        RankingProfile.objects.create(
            parameter_version=v,
            code=code,
            **dict(
                zip(
                    [
                        "price_weight",
                        "distance_weight",
                        "fit_weight",
                        "service_weight",
                        "reputation_weight",
                    ],
                    weights,
                )
            ),
        )
    ContractTemplate.objects.create(
        **base,
        body="Thuê quyền sử dụng không gian kho. Host không quản lý tồn kho hoặc xuất nhập hàng thay Renter. Đơn giá {rate} VND/m²/ngày. Thời hạn {start} đến trước {end}.",
    )
    cv = CompatibilityVersion.objects.create(**base)
    groups = [
        CargoGroup.objects.create(code=f"G{i}", name=name, description=name)
        for i, name in enumerate(
            [
                "Hàng khô đóng gói",
                "Thực phẩm đóng gói",
                "Hàng kiểm soát nhiệt độ",
                "Hóa mỹ phẩm thông thường",
            ],
            1,
        )
    ]
    for a, b in combinations_with_replacement(groups, 2):
        CompatibilityRule.objects.create(
            version=cv, group_a=a, group_b=b, compatible=not (a.code in ("G2", "G3") and b.code == "G4")
        )
    service = ServiceCatalog.objects.create(code="DOCK", name="Cầu xe nâng", active=True)
    for i, (name, region, rate) in enumerate(
        [
            ("Kho Cát Lái", "TP. Hồ Chí Minh", 5000),
            ("Kho Sóng Thần", "Bình Dương", 4200),
            ("Kho Long Thành", "Đồng Nai", 4600),
        ]
    ):
        w = Warehouse.objects.create(
            organization=host,
            name=name,
            address=region,
            region_code=region,
            latitude=["10.77", "10.89", "10.80"][i],
            longitude=["106.79", "106.75", "106.95"][i],
            status="ACTIVE",
        )
        from io import BytesIO
        from reportlab.pdfgen.canvas import Canvas

        buf = BytesIO()
        page = Canvas(buf)
        page.drawString(64, 720, f"SIMULATION - Safety document {i + 1}")
        page.save()
        doc = store(buf.getvalue(), "application/pdf")
        WarehouseDocument.objects.create(
            warehouse=w,
            file=doc,
            document_type="SAFETY",
            valid_from=today(),
            valid_until=today() + timedelta(days=730),
            status="APPROVED",
            reviewed_by=admin,
            reviewed_at=now(),
        )
        l = change(
            SpaceListing(
                warehouse=w,
                zone_code="A",
                zone_description="Khu A · Không gian mô phỏng",
                capacity_m2=100 + i * 50,
                available_from=today(),
                available_to=today() + timedelta(days=730),
                min_days=1,
                max_days=365,
                daily_rate=rate,
                temp_min=-5 if i == 2 else None,
                temp_max=15 if i == 2 else None,
                reviewed_by=admin,
                reviewed_at=now(),
            ),
            "ACTIVE",
            admin,
            initial=True,
        )
        for g in groups:
            ListingCargoPolicy.objects.create(listing=l, cargo_group=g, policy="ACCEPT")
        if i != 1:
            ListingService.objects.create(listing=l, service=service)


class Command(BaseCommand):
    def handle(self, **options):
        p = os.getenv("DEMO_PASSWORD", "")
        if len(p) < 12:
            raise CommandError("DEMO_PASSWORD phải có ít nhất 12 ký tự.")
        seed(p)
        self.stdout.write("SIMULATION • demo.invalid")
