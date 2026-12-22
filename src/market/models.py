"""D1–D11 • Physical mapping of WARESHARE_Relational_Schema §2, §4–5."""

from django.db import models as m
from django.db.models import Q, F
from django.utils.timezone import now


class Organization(m.Model):
    enterprise_code = m.CharField(unique=True, max_length=50)
    legal_name = m.CharField(max_length=250)
    address = m.TextField()
    representative_name = m.CharField(max_length=200)
    contact_email = m.CharField(null=True, blank=True, max_length=254)
    contact_phone = m.CharField(null=True, blank=True, max_length=30)
    status = m.CharField(max_length=32)
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "organization"
        constraints = [
            m.CheckConstraint(
                condition=Q(status__in=["PENDING_VERIFICATION", "VERIFIED", "REJECTED", "SUSPENDED"]),
                name="organization_ck0",
            ),
        ]


class OrganizationRole(m.Model):
    organization = m.ForeignKey("Organization", m.PROTECT, related_name="+", db_column="organization_id")
    role = m.CharField(max_length=12)
    status = m.CharField(max_length=20)

    class Meta:
        db_table = "organization_role"
        constraints = [
            m.CheckConstraint(condition=Q(role__in=["HOST", "RENTER"]), name="organization_role_ck0"),
            m.CheckConstraint(
                condition=Q(status__in=["REQUESTED", "APPROVED", "REVOKED"]),
                name="organization_role_ck1",
            ),
            m.UniqueConstraint(fields=["organization", "role"], name="organization_role_uq"),
        ]


class Membership(m.Model):
    organization = m.ForeignKey("Organization", m.PROTECT, related_name="+", db_column="organization_id")
    user = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="user_id")
    status = m.CharField(max_length=20)
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "membership"
        constraints = [
            m.CheckConstraint(condition=Q(status__in=["ACTIVE", "REVOKED"]), name="membership_ck0"),
            m.UniqueConstraint(fields=["organization", "user"], name="membership_uq"),
        ]


class Role(m.Model):
    code = m.CharField(unique=True, max_length=40)
    scope = m.CharField(max_length=15)
    description = m.TextField()

    class Meta:
        db_table = "role"
        constraints = [
            m.CheckConstraint(condition=Q(scope__in=["ORGANIZATION", "PLATFORM"]), name="role_ck0"),
        ]


class MembershipRole(m.Model):
    membership = m.ForeignKey("Membership", m.PROTECT, related_name="+", db_column="membership_id")
    role = m.ForeignKey("Role", m.PROTECT, related_name="+", db_column="role_id")

    class Meta:
        db_table = "membership_role"
        constraints = [
            m.UniqueConstraint(fields=["membership", "role"], name="membership_role_uq"),
        ]


class PlatformRole(m.Model):
    user = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="user_id")
    role = m.ForeignKey("Role", m.PROTECT, related_name="+", db_column="role_id")

    class Meta:
        db_table = "platform_role"
        constraints = [
            m.UniqueConstraint(fields=["user", "role"], name="platform_role_uq"),
        ]


class Permission(m.Model):
    code = m.CharField(unique=True, max_length=60)
    description = m.TextField()

    class Meta:
        db_table = "permission"


class RolePermission(m.Model):
    role = m.ForeignKey("Role", m.PROTECT, related_name="+", db_column="role_id")
    permission = m.ForeignKey("Permission", m.PROTECT, related_name="+", db_column="permission_id")

    class Meta:
        db_table = "role_permission"
        constraints = [
            m.UniqueConstraint(fields=["role", "permission"], name="role_permission_uq"),
        ]


class LoginAttempt(m.Model):
    account_key_hash = m.CharField(max_length=64)
    attempted_at = m.DateTimeField(default=now)
    succeeded = m.BooleanField()

    class Meta:
        db_table = "login_attempt"
        indexes = [
            m.Index(fields=["account_key_hash", "attempted_at"], name="login_attempt_ix0"),
        ]


class OrganizationDocument(m.Model):
    organization = m.ForeignKey("Organization", m.PROTECT, related_name="+", db_column="organization_id")
    file = m.ForeignKey("FileAsset", m.PROTECT, related_name="+", db_column="file_id")
    document_type = m.CharField(max_length=40)
    valid_until = m.DateField(null=True, blank=True)
    status = m.CharField(max_length=20)
    reviewed_by = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="reviewed_by", null=True, blank=True
    )
    reviewed_at = m.DateTimeField(null=True, blank=True)
    review_reason = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "organization_document"
        constraints = [
            m.CheckConstraint(
                condition=Q(status__in=["PENDING_REVIEW", "APPROVED", "REJECTED"]),
                name="organization_document_ck0",
            ),
        ]


class Warehouse(m.Model):
    organization = m.ForeignKey("Organization", m.PROTECT, related_name="+", db_column="organization_id")
    name = m.CharField(max_length=200)
    address = m.TextField()
    region_code = m.CharField(max_length=50)
    latitude = m.DecimalField(max_digits=9, decimal_places=6)
    longitude = m.DecimalField(max_digits=9, decimal_places=6)
    status = m.CharField(max_length=20)

    class Meta:
        db_table = "warehouse"
        constraints = [
            m.CheckConstraint(condition=Q(status__in=["ACTIVE", "INACTIVE"]), name="warehouse_ck0"),
            m.CheckConstraint(
                condition=Q(latitude__range=(-90, 90), longitude__range=(-180, 180)),
                name="warehouse_ck1",
            ),
        ]


class WarehouseDocument(m.Model):
    warehouse = m.ForeignKey("Warehouse", m.PROTECT, related_name="+", db_column="warehouse_id")
    file = m.ForeignKey("FileAsset", m.PROTECT, related_name="+", db_column="file_id")
    document_type = m.CharField(max_length=40)
    valid_from = m.DateField(null=True, blank=True)
    valid_until = m.DateField(null=True, blank=True)
    status = m.CharField(max_length=20)
    reviewed_by = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="reviewed_by", null=True, blank=True
    )
    reviewed_at = m.DateTimeField(null=True, blank=True)
    review_reason = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "warehouse_document"
        constraints = [
            m.CheckConstraint(
                condition=Q(status__in=["PENDING_REVIEW", "APPROVED", "REJECTED"]),
                name="warehouse_document_ck0",
            ),
            m.CheckConstraint(
                condition=Q(valid_from__lte=F("valid_until")), name="warehouse_document_ck1"
            ),
        ]
        indexes = [
            m.Index(fields=["status", "valid_until"], name="warehouse_document_ix0"),
        ]


class SpaceListing(m.Model):
    warehouse = m.ForeignKey("Warehouse", m.PROTECT, related_name="+", db_column="warehouse_id")
    zone_code = m.CharField(max_length=60)
    zone_description = m.TextField()
    capacity_m2 = m.DecimalField(max_digits=12, decimal_places=2)
    available_from = m.DateField()
    available_to = m.DateField()
    min_days = m.IntegerField()
    max_days = m.IntegerField()
    daily_rate = m.BigIntegerField()
    deposit_override = m.BigIntegerField(null=True, blank=True)
    temp_min = m.DecimalField(null=True, blank=True, max_digits=5, decimal_places=2)
    temp_max = m.DecimalField(null=True, blank=True, max_digits=5, decimal_places=2)
    status = m.CharField(max_length=32)
    reviewed_by = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="reviewed_by", null=True, blank=True
    )
    reviewed_at = m.DateTimeField(null=True, blank=True)
    review_reason = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "space_listing"
        constraints = [
            m.CheckConstraint(condition=Q(capacity_m2__gt=0), name="space_listing_ck0"),
            m.CheckConstraint(condition=Q(min_days__gt=0), name="space_listing_ck1"),
            m.CheckConstraint(condition=Q(daily_rate__gt=0), name="space_listing_ck2"),
            m.CheckConstraint(condition=Q(deposit_override__gt=0), name="space_listing_ck3"),
            m.CheckConstraint(
                condition=Q(temp_min__isnull=True, temp_max__isnull=True)
                | Q(temp_min__isnull=False, temp_max__isnull=False, temp_min__lte=F("temp_max")),
                name="space_listing_ck4",
            ),
            m.CheckConstraint(
                condition=Q(
                    status__in=[
                        "DRAFT",
                        "PENDING_REVIEW",
                        "ACTIVE",
                        "PAUSED",
                        "SUSPENDED",
                        "REJECTED",
                        "CLOSED",
                    ]
                ),
                name="space_listing_ck5",
            ),
            m.CheckConstraint(
                condition=Q(available_from__lt=F("available_to"), min_days__lte=F("max_days")),
                name="space_listing_ck6",
            ),
            m.UniqueConstraint(fields=["warehouse", "zone_code"], name="space_listing_uq"),
        ]


class ListingCargoPolicy(m.Model):
    listing = m.ForeignKey("SpaceListing", m.PROTECT, related_name="+", db_column="listing_id")
    cargo_group = m.ForeignKey("CargoGroup", m.PROTECT, related_name="+", db_column="cargo_group_id")
    policy = m.CharField(max_length=12)

    class Meta:
        db_table = "listing_cargo_policy"
        constraints = [
            m.CheckConstraint(
                condition=Q(policy__in=["ACCEPT", "REJECT", "NEARBY"]), name="listing_cargo_policy_ck0"
            ),
            m.UniqueConstraint(
                fields=["listing", "cargo_group", "policy"], name="listing_cargo_policy_uq"
            ),
        ]


class ServiceCatalog(m.Model):
    code = m.CharField(unique=True, max_length=40)
    name = m.CharField(max_length=100)
    active = m.BooleanField()

    class Meta:
        db_table = "service_catalog"


class ListingService(m.Model):
    listing = m.ForeignKey("SpaceListing", m.PROTECT, related_name="+", db_column="listing_id")
    service = m.ForeignKey("ServiceCatalog", m.PROTECT, related_name="+", db_column="service_id")

    class Meta:
        db_table = "listing_service"
        constraints = [
            m.UniqueConstraint(fields=["listing", "service"], name="listing_service_uq"),
        ]


class CargoGroup(m.Model):
    code = m.CharField(unique=True, max_length=2)
    name = m.CharField(max_length=150)
    description = m.TextField()

    class Meta:
        db_table = "cargo_group"
        constraints = [
            m.CheckConstraint(condition=Q(code__in=["G1", "G2", "G3", "G4"]), name="cargo_group_ck0"),
        ]


class CompatibilityVersion(m.Model):
    version_no = m.IntegerField(unique=True)
    effective_at = m.DateTimeField(unique=True)
    published_at = m.DateTimeField(null=True, blank=True)
    created_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="created_by")

    class Meta:
        db_table = "compatibility_version"
        constraints = [
            m.CheckConstraint(condition=Q(version_no__gt=0), name="compatibility_version_ck0"),
        ]


class CompatibilityRule(m.Model):
    version = m.ForeignKey("CompatibilityVersion", m.PROTECT, related_name="+", db_column="version_id")
    group_a = m.ForeignKey("CargoGroup", m.PROTECT, related_name="+", db_column="group_a_id")
    group_b = m.ForeignKey("CargoGroup", m.PROTECT, related_name="+", db_column="group_b_id")
    compatible = m.BooleanField()

    class Meta:
        db_table = "compatibility_rule"
        constraints = [
            m.CheckConstraint(
                condition=Q(group_a_id__lt=F("group_b_id"))
                | Q(group_a_id=F("group_b_id"), compatible=True),
                name="compatibility_rule_ck0",
            ),
            m.UniqueConstraint(fields=["version", "group_a", "group_b"], name="compatibility_rule_uq"),
        ]


class ParameterVersion(m.Model):
    version_no = m.IntegerField(unique=True)
    effective_at = m.DateTimeField(unique=True)
    published_at = m.DateTimeField(null=True, blank=True)
    created_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="created_by")
    response_hours = m.IntegerField()
    hold_hours = m.IntegerField()
    qr_hours = m.IntegerField()
    claim_hours = m.IntegerField()
    overdue_days = m.IntegerField()
    photo_min = m.IntegerField()
    commission_pct = m.DecimalField(max_digits=5, decimal_places=2)
    cancel_days_1 = m.IntegerField()
    cancel_days_2 = m.IntegerField()
    cancel_pct_1 = m.DecimalField(max_digits=5, decimal_places=2)
    cancel_pct_2 = m.DecimalField(max_digits=5, decimal_places=2)
    cancel_pct_3 = m.DecimalField(max_digits=5, decimal_places=2)
    review_min = m.IntegerField()
    dispute_hours = m.IntegerField()
    period_days = m.IntegerField()
    retention_days = m.IntegerField()
    notification_max_attempts = m.IntegerField()

    class Meta:
        db_table = "parameter_version"
        constraints = [
            m.CheckConstraint(condition=Q(version_no__gt=0), name="parameter_version_ck0"),
            m.CheckConstraint(condition=Q(response_hours__gt=0), name="parameter_version_ck1"),
            m.CheckConstraint(condition=Q(hold_hours__gt=0), name="parameter_version_ck2"),
            m.CheckConstraint(condition=Q(qr_hours__gt=0), name="parameter_version_ck3"),
            m.CheckConstraint(condition=Q(claim_hours__gt=0), name="parameter_version_ck4"),
            m.CheckConstraint(condition=Q(overdue_days__gt=0), name="parameter_version_ck5"),
            m.CheckConstraint(condition=Q(photo_min__gt=0), name="parameter_version_ck6"),
            m.CheckConstraint(condition=Q(commission_pct__range=(0, 100)), name="parameter_version_ck7"),
            m.CheckConstraint(condition=Q(cancel_pct_1__range=(0, 100)), name="parameter_version_ck8"),
            m.CheckConstraint(condition=Q(cancel_pct_2__range=(0, 100)), name="parameter_version_ck9"),
            m.CheckConstraint(condition=Q(cancel_pct_3__range=(0, 100)), name="parameter_version_ck10"),
            m.CheckConstraint(condition=Q(review_min__gt=0), name="parameter_version_ck11"),
            m.CheckConstraint(condition=Q(dispute_hours__gt=0), name="parameter_version_ck12"),
            m.CheckConstraint(condition=Q(period_days__gt=0), name="parameter_version_ck13"),
            m.CheckConstraint(condition=Q(retention_days__gt=0), name="parameter_version_ck14"),
            m.CheckConstraint(
                condition=Q(notification_max_attempts__gt=0), name="parameter_version_ck15"
            ),
            m.CheckConstraint(
                condition=Q(cancel_days_1__gt=F("cancel_days_2"), cancel_days_2__gte=0),
                name="parameter_version_ck16",
            ),
        ]


class RankingProfile(m.Model):
    parameter_version = m.ForeignKey(
        "ParameterVersion", m.PROTECT, related_name="+", db_column="parameter_version_id"
    )
    code = m.CharField(max_length=20)
    price_weight = m.DecimalField(max_digits=5, decimal_places=2)
    distance_weight = m.DecimalField(max_digits=5, decimal_places=2)
    fit_weight = m.DecimalField(max_digits=5, decimal_places=2)
    service_weight = m.DecimalField(max_digits=5, decimal_places=2)
    reputation_weight = m.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = "ranking_profile"
        constraints = [
            m.CheckConstraint(
                condition=Q(code__in=["BALANCED", "PRICE", "NEAR", "TRUST"]), name="ranking_profile_ck0"
            ),
            m.CheckConstraint(condition=Q(price_weight__range=(0, 100)), name="ranking_profile_ck1"),
            m.CheckConstraint(condition=Q(distance_weight__range=(0, 100)), name="ranking_profile_ck2"),
            m.CheckConstraint(condition=Q(fit_weight__range=(0, 100)), name="ranking_profile_ck3"),
            m.CheckConstraint(condition=Q(service_weight__range=(0, 100)), name="ranking_profile_ck4"),
            m.CheckConstraint(
                condition=Q(reputation_weight__range=(0, 100)), name="ranking_profile_ck5"
            ),
            m.CheckConstraint(
                condition=Q(
                    price_weight=100
                    - F("distance_weight")
                    - F("fit_weight")
                    - F("service_weight")
                    - F("reputation_weight")
                ),
                name="ranking_profile_ck6",
            ),
            m.UniqueConstraint(fields=["parameter_version", "code"], name="ranking_profile_uq"),
        ]


class ContractTemplate(m.Model):
    version_no = m.IntegerField(unique=True)
    effective_at = m.DateTimeField(unique=True)
    body = m.TextField()
    published_at = m.DateTimeField(null=True, blank=True)
    created_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="created_by")

    class Meta:
        db_table = "contract_template"
        constraints = [
            m.CheckConstraint(condition=Q(version_no__gt=0), name="contract_template_ck0"),
        ]


class Booking(m.Model):
    listing = m.ForeignKey("SpaceListing", m.PROTECT, related_name="+", db_column="listing_id")
    renter_org = m.ForeignKey("Organization", m.PROTECT, related_name="+", db_column="renter_org_id")
    requested_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="requested_by")
    parameter_version = m.ForeignKey(
        "ParameterVersion",
        m.PROTECT,
        related_name="+",
        db_column="parameter_version_id",
        null=True,
        blank=True,
    )
    start_date = m.DateField()
    original_end_date = m.DateField()
    end_date = m.DateField()
    area_m2 = m.DecimalField(max_digits=12, decimal_places=2)
    accepted_daily_rate = m.BigIntegerField(null=True, blank=True)
    accepted_deposit = m.BigIntegerField(null=True, blank=True)
    status = m.CharField(max_length=32)
    requested_at = m.DateTimeField(default=now)
    response_deadline = m.DateTimeField()
    accepted_at = m.DateTimeField(null=True, blank=True)
    hold_deadline = m.DateTimeField(null=True, blank=True)
    confirmed_at = m.DateTimeField(null=True, blank=True)
    checked_out_at = m.DateTimeField(null=True, blank=True)
    claim_deadline = m.DateTimeField(null=True, blank=True)
    updated_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "booking"
        constraints = [
            m.CheckConstraint(condition=Q(area_m2__gt=0), name="booking_ck0"),
            m.CheckConstraint(condition=Q(accepted_daily_rate__gt=0), name="booking_ck1"),
            m.CheckConstraint(condition=Q(accepted_deposit__gt=0), name="booking_ck2"),
            m.CheckConstraint(
                condition=Q(
                    status__in=[
                        "REQUESTED",
                        "ACCEPTED",
                        "CONFIRMED",
                        "IN_STORAGE",
                        "TERMINATED",
                        "CHECKED_OUT",
                        "COMPLETED",
                        "REJECTED",
                        "EXPIRED",
                        "WITHDRAWN",
                        "CANCELLED",
                    ]
                ),
                name="booking_ck3",
            ),
            m.CheckConstraint(
                condition=Q(start_date__lt=F("original_end_date"), original_end_date__lte=F("end_date")),
                name="booking_ck4",
            ),
            m.CheckConstraint(
                condition=Q(
                    status__in=["REQUESTED", "EXPIRED", "REJECTED", "WITHDRAWN", "CANCELLED"],
                    accepted_at__isnull=True,
                )
                | Q(
                    accepted_at__isnull=False,
                    parameter_version__isnull=False,
                    accepted_daily_rate__isnull=False,
                    accepted_deposit__isnull=False,
                    hold_deadline__isnull=False,
                ),
                name="booking_ck5",
            ),
        ]
        indexes = [
            m.Index(fields=["listing", "status", "start_date", "end_date"], name="booking_ix0"),
            m.Index(fields=["status", "response_deadline"], name="booking_ix1"),
            m.Index(fields=["status", "hold_deadline"], name="booking_ix2"),
            m.Index(fields=["status", "claim_deadline"], name="booking_ix3"),
        ]


class CargoDeclarationLine(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    cargo_group = m.ForeignKey("CargoGroup", m.PROTECT, related_name="+", db_column="cargo_group_id")
    line_no = m.IntegerField()
    description = m.TextField()
    hs_code = m.CharField(null=True, blank=True, max_length=20)
    packaging = m.CharField(max_length=100)
    quantity = m.DecimalField(max_digits=14, decimal_places=3)
    unit = m.CharField(max_length=30)
    weight_kg = m.DecimalField(max_digits=14, decimal_places=3)
    declared_value = m.BigIntegerField()
    excluded_confirmed = m.BooleanField()
    temp_min = m.DecimalField(null=True, blank=True, max_digits=5, decimal_places=2)
    temp_max = m.DecimalField(null=True, blank=True, max_digits=5, decimal_places=2)

    class Meta:
        db_table = "cargo_declaration_line"
        constraints = [
            m.CheckConstraint(condition=Q(line_no__gt=0), name="cargo_declaration_line_ck0"),
            m.CheckConstraint(condition=Q(quantity__gt=0), name="cargo_declaration_line_ck1"),
            m.CheckConstraint(condition=Q(weight_kg__gte=0), name="cargo_declaration_line_ck2"),
            m.CheckConstraint(condition=Q(declared_value__gte=0), name="cargo_declaration_line_ck3"),
            m.CheckConstraint(
                condition=Q(temp_min__isnull=True, temp_max__isnull=True)
                | Q(temp_min__isnull=False, temp_max__isnull=False, temp_min__lte=F("temp_max")),
                name="cargo_declaration_line_ck4",
            ),
            m.UniqueConstraint(fields=["booking", "line_no"], name="cargo_declaration_line_uq"),
        ]


class MatchCheckResult(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    compatibility_version = m.ForeignKey(
        "CompatibilityVersion", m.PROTECT, related_name="+", db_column="compatibility_version_id"
    )
    ranking_profile = m.ForeignKey(
        "RankingProfile",
        m.PROTECT,
        related_name="+",
        db_column="ranking_profile_id",
        null=True,
        blank=True,
    )
    amendment = m.ForeignKey(
        "Amendment", m.PROTECT, related_name="+", db_column="amendment_id", null=True, blank=True
    )
    stage = m.CharField(max_length=15)
    checked_at = m.DateTimeField(default=now)
    passed = m.BooleanField()
    input_snapshot = m.JSONField()
    filter_results = m.JSONField()
    ranking_snapshot = m.JSONField(null=True, blank=True)

    class Meta:
        db_table = "match_check_result"
        constraints = [
            m.CheckConstraint(
                condition=Q(stage__in=["REQUEST", "ACCEPT", "EXTEND"]), name="match_check_result_ck0"
            ),
        ]


class CapacityReservation(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    amendment = m.OneToOneField(
        "Amendment", m.PROTECT, related_name="+", db_column="amendment_id", null=True, blank=True
    )
    start_date = m.DateField()
    end_date = m.DateField()
    status = m.CharField(max_length=20)
    hold_until = m.DateTimeField(null=True, blank=True)
    released_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "capacity_reservation"
        constraints = [
            m.CheckConstraint(
                condition=Q(status__in=["HELD", "COMMITTED", "RELEASED", "EXPIRED"]),
                name="capacity_reservation_ck0",
            ),
            m.CheckConstraint(
                condition=Q(start_date__lt=F("end_date")), name="capacity_reservation_ck1"
            ),
            m.CheckConstraint(
                condition=~Q(status="HELD") | Q(hold_until__isnull=False),
                name="capacity_reservation_ck2",
            ),
            m.UniqueConstraint(
                fields=["booking"],
                condition=Q(amendment__isnull=True),
                name="capacity_reservation_part0",
            ),
        ]
        indexes = [
            m.Index(
                fields=["booking", "status", "start_date", "end_date"], name="capacity_reservation_ix0"
            ),
        ]


class BookingChange(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    requested_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="requested_by")
    change_type = m.CharField(max_length=15)
    reason = m.TextField()
    evidence_file = m.ForeignKey(
        "FileAsset", m.PROTECT, related_name="+", db_column="evidence_file_id", null=True, blank=True
    )
    status = m.CharField(max_length=20)
    requested_at = m.DateTimeField(default=now)
    decided_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "booking_change"
        constraints = [
            m.CheckConstraint(
                condition=Q(change_type__in=["CANCEL", "TERMINATE"]), name="booking_change_ck0"
            ),
            m.CheckConstraint(
                condition=Q(status__in=["REQUESTED", "APPROVED", "REJECTED", "EXECUTED"]),
                name="booking_change_ck1",
            ),
        ]


class BookingChangeConsent(m.Model):
    change = m.ForeignKey("BookingChange", m.PROTECT, related_name="+", db_column="change_id")
    party = m.CharField(max_length=10)
    actor = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="actor_id")
    decision = m.CharField(max_length=12)
    decided_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "booking_change_consent"
        constraints = [
            m.CheckConstraint(
                condition=Q(party__in=["HOST", "RENTER"]), name="booking_change_consent_ck0"
            ),
            m.UniqueConstraint(fields=["change", "party"], name="booking_change_consent_uq"),
        ]


class Contract(m.Model):
    booking = m.OneToOneField("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    status = m.CharField(max_length=32)
    created_at = m.DateTimeField(default=now)
    activated_at = m.DateTimeField(null=True, blank=True)
    ended_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "contract"
        constraints = [
            m.CheckConstraint(
                condition=Q(
                    status__in=[
                        "DRAFT",
                        "AWAITING_SIGNATURES",
                        "FULLY_EXECUTED",
                        "ACTIVE",
                        "EXPIRED",
                        "TERMINATED",
                        "CANCELLED",
                    ]
                ),
                name="contract_ck0",
            ),
        ]


class Amendment(m.Model):
    contract = m.ForeignKey("Contract", m.PROTECT, related_name="+", db_column="contract_id")
    requested_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="requested_by")
    proposed_end = m.DateField()
    old_end = m.DateField()
    status = m.CharField(max_length=32)
    requested_at = m.DateTimeField(default=now)
    accepted_at = m.DateTimeField(null=True, blank=True)
    hold_deadline = m.DateTimeField(null=True, blank=True)
    executed_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "amendment"
        constraints = [
            m.CheckConstraint(
                condition=Q(
                    status__in=["DRAFT", "AWAITING_SIGNATURES", "EXECUTED", "REJECTED", "EXPIRED"]
                ),
                name="amendment_ck0",
            ),
            m.CheckConstraint(condition=Q(proposed_end__gt=F("old_end")), name="amendment_ck1"),
            m.UniqueConstraint(
                fields=["contract"],
                condition=Q(status__in=["DRAFT", "AWAITING_SIGNATURES"]),
                name="amendment_part0",
            ),
        ]


class AmendmentConsent(m.Model):
    amendment = m.ForeignKey("Amendment", m.PROTECT, related_name="+", db_column="amendment_id")
    party = m.CharField(max_length=10)
    actor = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="actor_id")
    decision = m.CharField(max_length=12)
    decided_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "amendment_consent"
        constraints = [
            m.CheckConstraint(condition=Q(party__in=["HOST", "RENTER"]), name="amendment_consent_ck0"),
            m.UniqueConstraint(fields=["amendment", "party"], name="amendment_consent_uq"),
        ]


class AgreementDocument(m.Model):
    contract = m.ForeignKey("Contract", m.PROTECT, related_name="+", db_column="contract_id")
    amendment = m.OneToOneField(
        "Amendment", m.PROTECT, related_name="+", db_column="amendment_id", null=True, blank=True
    )
    template = m.ForeignKey("ContractTemplate", m.PROTECT, related_name="+", db_column="template_id")
    draft_file = m.ForeignKey(
        "FileAsset", m.PROTECT, related_name="+", db_column="draft_file_id", null=True, blank=True
    )
    signed_file = m.ForeignKey(
        "FileAsset", m.PROTECT, related_name="+", db_column="signed_file_id", null=True, blank=True
    )
    provider_ref = m.CharField(null=True, blank=True, max_length=100)
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "agreement_document"
        constraints = [
            m.UniqueConstraint(
                fields=["contract"], condition=Q(amendment__isnull=True), name="agreement_document_part0"
            ),
            m.UniqueConstraint(
                fields=["provider_ref"],
                condition=Q(provider_ref__isnull=False),
                name="agreement_document_part1",
            ),
        ]


class SignatureEvent(m.Model):
    document = m.ForeignKey("AgreementDocument", m.PROTECT, related_name="+", db_column="document_id")
    signer = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="signer_id")
    party = m.CharField(max_length=10)
    request_key = m.CharField(unique=True, max_length=100)
    provider_event_ref = m.CharField(null=True, blank=True, max_length=100)
    status = m.CharField(max_length=20)
    occurred_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "signature_event"
        constraints = [
            m.CheckConstraint(condition=Q(party__in=["HOST", "RENTER"]), name="signature_event_ck0"),
            m.CheckConstraint(
                condition=Q(status__in=["PENDING", "SUCCEEDED", "FAILED"]), name="signature_event_ck1"
            ),
            m.UniqueConstraint(
                fields=["document", "party"],
                condition=Q(status="SUCCEEDED"),
                name="signature_event_part0",
            ),
            m.UniqueConstraint(
                fields=["document", "party"], condition=Q(status="PENDING"), name="signature_event_part1"
            ),
            m.UniqueConstraint(
                fields=["provider_event_ref"],
                condition=Q(provider_event_ref__isnull=False),
                name="signature_event_part2",
            ),
        ]


class InsuranceReference(m.Model):
    contract = m.ForeignKey("Contract", m.PROTECT, related_name="+", db_column="contract_id")
    submitted_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="submitted_by")
    certificate_no = m.CharField(max_length=100)
    insured_value = m.BigIntegerField()
    valid_from = m.DateField()
    valid_to = m.DateField()
    file = m.ForeignKey(
        "FileAsset", m.PROTECT, related_name="+", db_column="file_id", null=True, blank=True
    )

    class Meta:
        db_table = "insurance_reference"
        constraints = [
            m.CheckConstraint(condition=Q(insured_value__gte=0), name="insurance_reference_ck0"),
            m.CheckConstraint(
                condition=Q(valid_from__lte=F("valid_to")), name="insurance_reference_ck1"
            ),
        ]


class PaymentScheduleItem(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    amendment = m.ForeignKey(
        "Amendment", m.PROTECT, related_name="+", db_column="amendment_id", null=True, blank=True
    )
    kind = m.CharField(max_length=10)
    sequence_no = m.IntegerField()
    period_start = m.DateField(null=True, blank=True)
    period_end = m.DateField(null=True, blank=True)
    due_at = m.DateTimeField()
    amount = m.BigIntegerField()
    status = m.CharField(max_length=32)

    class Meta:
        db_table = "payment_schedule_item"
        constraints = [
            m.CheckConstraint(
                condition=Q(kind__in=["RENT", "DEPOSIT"]), name="payment_schedule_item_ck0"
            ),
            m.CheckConstraint(condition=Q(amount__gte=0), name="payment_schedule_item_ck1"),
            m.CheckConstraint(
                condition=Q(
                    status__in=[
                        "SCHEDULED",
                        "DUE",
                        "PAID",
                        "OVERDUE",
                        "PARTIALLY_REFUNDED",
                        "REFUNDED",
                        "CANCELLED",
                    ]
                ),
                name="payment_schedule_item_ck2",
            ),
            m.CheckConstraint(
                condition=Q(kind="DEPOSIT", period_start__isnull=True, period_end__isnull=True)
                | Q(
                    kind="RENT",
                    period_start__isnull=False,
                    period_end__isnull=False,
                    period_start__lt=F("period_end"),
                ),
                name="payment_schedule_item_ck3",
            ),
            m.UniqueConstraint(
                fields=["booking", "kind", "sequence_no"], name="payment_schedule_item_uq"
            ),
            m.UniqueConstraint(
                fields=["booking"], condition=Q(kind="DEPOSIT"), name="payment_schedule_item_part0"
            ),
        ]
        indexes = [
            m.Index(fields=["status", "due_at"], name="payment_schedule_item_ix0"),
        ]


class FinancialObligation(m.Model):
    schedule_item = m.ForeignKey(
        "PaymentScheduleItem", m.PROTECT, related_name="+", db_column="schedule_item_id"
    )
    dispute_hold = m.ForeignKey(
        "DisputeHold", m.PROTECT, related_name="+", db_column="dispute_hold_id", null=True, blank=True
    )
    business_key = m.CharField(unique=True, max_length=120)
    kind = m.CharField(max_length=24)
    amount = m.BigIntegerField()
    status = m.CharField(max_length=20)
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "financial_obligation"
        constraints = [
            m.CheckConstraint(
                condition=Q(
                    kind__in=[
                        "COLLECT",
                        "REFUND",
                        "PAYOUT_HOST",
                        "PAYOUT_FEE",
                        "RECOVER_HOST",
                        "RECOVER_FEE",
                        "COMPENSATION",
                    ]
                ),
                name="financial_obligation_ck0",
            ),
            m.CheckConstraint(condition=Q(amount__gt=0), name="financial_obligation_ck1"),
            m.CheckConstraint(
                condition=Q(status__in=["OPEN", "PENDING", "SETTLED", "CANCELLED"]),
                name="financial_obligation_ck2",
            ),
        ]


class PaymentTransaction(m.Model):
    obligation = m.ForeignKey(
        "FinancialObligation", m.PROTECT, related_name="+", db_column="obligation_id"
    )
    attempt_no = m.IntegerField()
    request_key = m.CharField(unique=True, max_length=120)
    psp_ref = m.CharField(null=True, blank=True, max_length=120)
    status = m.CharField(max_length=20)
    created_at = m.DateTimeField(default=now)
    sent_at = m.DateTimeField(null=True, blank=True)
    resolved_at = m.DateTimeField(null=True, blank=True)
    actual_amount = m.BigIntegerField(null=True, blank=True)
    failure_reason = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "payment_transaction"
        constraints = [
            m.CheckConstraint(condition=Q(attempt_no__gt=0), name="payment_transaction_ck0"),
            m.CheckConstraint(
                condition=Q(status__in=["PENDING", "SUCCEEDED", "FAILED"]),
                name="payment_transaction_ck1",
            ),
            m.CheckConstraint(condition=Q(actual_amount__gte=0), name="payment_transaction_ck2"),
            m.UniqueConstraint(fields=["obligation", "attempt_no"], name="payment_transaction_uq"),
            m.UniqueConstraint(
                fields=["obligation"],
                condition=Q(status__in=["PENDING", "SUCCEEDED"]),
                name="payment_transaction_part0",
            ),
            m.UniqueConstraint(
                fields=["psp_ref"], condition=Q(psp_ref__isnull=False), name="payment_transaction_part1"
            ),
        ]


class ReconciliationRecord(m.Model):
    transaction = m.ForeignKey(
        "PaymentTransaction", m.PROTECT, related_name="+", db_column="transaction_id"
    )
    finance_user = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="finance_user_id", null=True, blank=True
    )
    observed_amount = m.BigIntegerField(null=True, blank=True)
    observed_status = m.CharField(max_length=20)
    result = m.CharField(max_length=20)
    checked_at = m.DateTimeField(default=now)
    note = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "reconciliation_record"
        constraints = [
            m.CheckConstraint(condition=Q(observed_amount__gte=0), name="reconciliation_record_ck0"),
        ]


class CommissionRecord(m.Model):
    schedule_item = m.OneToOneField(
        "PaymentScheduleItem", m.PROTECT, related_name="+", db_column="schedule_item_id"
    )
    status = m.CharField(max_length=20)
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "commission_record"
        constraints = [
            m.CheckConstraint(
                condition=Q(status__in=["CALCULATED", "SETTLED", "ADJUSTED", "VOIDED"]),
                name="commission_record_ck0",
            ),
        ]


class CommissionRevision(m.Model):
    commission = m.ForeignKey("CommissionRecord", m.PROTECT, related_name="+", db_column="commission_id")
    revision_no = m.IntegerField()
    net_rent = m.BigIntegerField()
    fee = m.BigIntegerField()
    host_net = m.BigIntegerField()
    created_at = m.DateTimeField(default=now)
    settled_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "commission_revision"
        constraints = [
            m.CheckConstraint(condition=Q(revision_no__gt=0), name="commission_revision_ck0"),
            m.CheckConstraint(condition=Q(net_rent__gte=0), name="commission_revision_ck1"),
            m.CheckConstraint(condition=Q(fee__gte=0), name="commission_revision_ck2"),
            m.CheckConstraint(condition=Q(host_net__gte=0), name="commission_revision_ck3"),
            m.CheckConstraint(
                condition=Q(net_rent=F("fee") + F("host_net")), name="commission_revision_ck4"
            ),
            m.UniqueConstraint(fields=["commission", "revision_no"], name="commission_revision_uq"),
        ]


class CommissionObligation(m.Model):
    revision = m.ForeignKey("CommissionRevision", m.PROTECT, related_name="+", db_column="revision_id")
    obligation = m.OneToOneField(
        "FinancialObligation", m.PROTECT, related_name="+", db_column="obligation_id"
    )

    class Meta:
        db_table = "commission_obligation"


class HandoverSession(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    kind = m.CharField(max_length=10)
    status = m.CharField(null=True, blank=True, max_length=32)
    proposed_start = m.DateTimeField()
    proposed_end = m.DateTimeField()
    proposed_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="proposed_by")
    schedule_confirmed_by = m.ForeignKey(
        "identity.User",
        m.PROTECT,
        related_name="+",
        db_column="schedule_confirmed_by",
        null=True,
        blank=True,
    )
    schedule_confirmed_at = m.DateTimeField(null=True, blank=True)
    opened_at = m.DateTimeField(null=True, blank=True)
    opened_by = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="opened_by", null=True, blank=True
    )
    device_label = m.CharField(null=True, blank=True, max_length=100)
    renter_present_at = m.DateTimeField(null=True, blank=True)
    completed_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "handover_session"
        constraints = [
            m.CheckConstraint(
                condition=Q(kind__in=["CHECK_IN", "CHECK_OUT"]), name="handover_session_ck0"
            ),
            m.CheckConstraint(
                condition=Q(
                    status__in=[
                        "ISSUED",
                        "OPENED",
                        "PENDING_CONFIRMATION",
                        "CONFIRMED",
                        "CONFIRMED_WITH_RESERVATION",
                        "DISCREPANCY",
                        "REJECTED_BY_HOST",
                        "ESCALATED",
                        "EXPIRED",
                    ]
                ),
                name="handover_session_ck1",
            ),
            m.CheckConstraint(
                condition=Q(proposed_start__lt=F("proposed_end")), name="handover_session_ck2"
            ),
            m.UniqueConstraint(fields=["booking", "kind"], name="handover_session_uq"),
        ]


class HandoverToken(m.Model):
    session = m.ForeignKey("HandoverSession", m.PROTECT, related_name="+", db_column="session_id")
    token_hash = m.CharField(unique=True, max_length=64)
    issued_at = m.DateTimeField(default=now)
    expires_at = m.DateTimeField()
    consumed_at = m.DateTimeField(null=True, blank=True)
    revoked_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "handover_token"
        constraints = [
            m.CheckConstraint(condition=Q(expires_at__gt=F("issued_at")), name="handover_token_ck0"),
            m.UniqueConstraint(
                fields=["session"],
                condition=Q(consumed_at__isnull=True, revoked_at__isnull=True),
                name="handover_token_part0",
            ),
        ]


class HandoverRevision(m.Model):
    session = m.ForeignKey("HandoverSession", m.PROTECT, related_name="+", db_column="session_id")
    revision_no = m.IntegerField()
    checklist = m.JSONField()
    notes = m.TextField(null=True, blank=True)
    created_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="created_by")
    created_at = m.DateTimeField(default=now)
    submitted_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "handover_revision"
        constraints = [
            m.CheckConstraint(condition=Q(revision_no__gt=0), name="handover_revision_ck0"),
            m.UniqueConstraint(fields=["session", "revision_no"], name="handover_revision_uq"),
        ]


class HandoverLine(m.Model):
    revision = m.ForeignKey("HandoverRevision", m.PROTECT, related_name="+", db_column="revision_id")
    cargo_line = m.ForeignKey(
        "CargoDeclarationLine", m.PROTECT, related_name="+", db_column="cargo_line_id"
    )
    quantity = m.DecimalField(max_digits=14, decimal_places=3)
    weight_kg = m.DecimalField(max_digits=14, decimal_places=3)
    condition_note = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "handover_line"
        constraints = [
            m.CheckConstraint(condition=Q(quantity__gte=0), name="handover_line_ck0"),
            m.CheckConstraint(condition=Q(weight_kg__gte=0), name="handover_line_ck1"),
            m.UniqueConstraint(fields=["revision", "cargo_line"], name="handover_line_uq"),
        ]


class HandoverEvidence(m.Model):
    revision = m.ForeignKey("HandoverRevision", m.PROTECT, related_name="+", db_column="revision_id")
    file = m.ForeignKey("FileAsset", m.PROTECT, related_name="+", db_column="file_id")

    class Meta:
        db_table = "handover_evidence"
        constraints = [
            m.UniqueConstraint(fields=["revision", "file"], name="handover_evidence_uq"),
        ]


class HandoverConfirmation(m.Model):
    revision = m.ForeignKey("HandoverRevision", m.PROTECT, related_name="+", db_column="revision_id")
    party = m.CharField(max_length=10)
    confirmed_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="confirmed_by")
    decision = m.CharField(max_length=20)
    reservation_note = m.TextField(null=True, blank=True)
    decided_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "handover_confirmation"
        constraints = [
            m.CheckConstraint(
                condition=Q(party__in=["HOST", "RENTER"]), name="handover_confirmation_ck0"
            ),
            m.CheckConstraint(
                condition=Q(decision__in=["ACCEPT", "RESERVE", "REJECT"]),
                name="handover_confirmation_ck1",
            ),
            m.CheckConstraint(
                condition=Q(decision="ACCEPT")
                | (Q(reservation_note__isnull=False) & ~Q(reservation_note="")),
                name="handover_confirmation_ck2",
            ),
            m.UniqueConstraint(fields=["revision", "party"], name="handover_confirmation_uq"),
        ]


class Incident(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    reported_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="reported_by")
    category = m.CharField(max_length=40)
    description = m.TextField()
    occurred_at = m.DateTimeField(default=now)
    reported_at = m.DateTimeField(default=now)
    status = m.CharField(max_length=20)
    outside_claim = m.BooleanField()
    resolution_note = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "incident"
        constraints = [
            m.CheckConstraint(condition=Q(status__in=["OPENED", "CLOSED"]), name="incident_ck0"),
        ]


class IncidentEvidence(m.Model):
    incident = m.ForeignKey("Incident", m.PROTECT, related_name="+", db_column="incident_id")
    file = m.ForeignKey("FileAsset", m.PROTECT, related_name="+", db_column="file_id")

    class Meta:
        db_table = "incident_evidence"
        constraints = [
            m.UniqueConstraint(fields=["incident", "file"], name="incident_evidence_uq"),
        ]


class DisputeCase(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    incident = m.ForeignKey(
        "Incident", m.PROTECT, related_name="+", db_column="incident_id", null=True, blank=True
    )
    handover_session = m.ForeignKey(
        "HandoverSession",
        m.PROTECT,
        related_name="+",
        db_column="handover_session_id",
        null=True,
        blank=True,
    )
    opened_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="opened_by")
    support_user = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="support_user_id", null=True, blank=True
    )
    claim_amount = m.BigIntegerField()
    reason = m.TextField()
    status = m.CharField(max_length=32)
    opened_at = m.DateTimeField(default=now)
    response_deadline = m.DateTimeField(null=True, blank=True)
    closed_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "dispute_case"
        constraints = [
            m.CheckConstraint(condition=Q(claim_amount__gte=0), name="dispute_case_ck0"),
            m.CheckConstraint(
                condition=Q(
                    status__in=[
                        "OPENED",
                        "UNDER_REVIEW",
                        "AWAITING_RESPONSE",
                        "MEDIATION",
                        "RESOLVED",
                        "ESCALATED_EXTERNALLY",
                        "CLOSED",
                    ]
                ),
                name="dispute_case_ck1",
            ),
        ]
        indexes = [
            m.Index(fields=["booking", "status"], name="dispute_case_ix0"),
        ]


class DisputeBlock(m.Model):
    dispute = m.ForeignKey("DisputeCase", m.PROTECT, related_name="+", db_column="dispute_id")
    schedule_item = m.ForeignKey(
        "PaymentScheduleItem", m.PROTECT, related_name="+", db_column="schedule_item_id"
    )
    created_at = m.DateTimeField(default=now)
    cleared_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "dispute_block"
        constraints = [
            m.UniqueConstraint(fields=["dispute", "schedule_item"], name="dispute_block_uq"),
        ]


class DisputeMessage(m.Model):
    dispute = m.ForeignKey("DisputeCase", m.PROTECT, related_name="+", db_column="dispute_id")
    author = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="author_id")
    body = m.TextField()
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "dispute_message"


class DisputeEvidence(m.Model):
    dispute = m.ForeignKey("DisputeCase", m.PROTECT, related_name="+", db_column="dispute_id")
    file = m.ForeignKey("FileAsset", m.PROTECT, related_name="+", db_column="file_id")

    class Meta:
        db_table = "dispute_evidence"
        constraints = [
            m.UniqueConstraint(fields=["dispute", "file"], name="dispute_evidence_uq"),
        ]


class MediationResult(m.Model):
    dispute = m.ForeignKey("DisputeCase", m.PROTECT, related_name="+", db_column="dispute_id")
    proposed_by = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="proposed_by")
    proposed_at = m.DateTimeField(default=now)
    basis = m.CharField(max_length=20)
    allocation_host = m.BigIntegerField()
    allocation_renter = m.BigIntegerField()
    note = m.TextField()
    decision_file = m.ForeignKey(
        "FileAsset", m.PROTECT, related_name="+", db_column="decision_file_id", null=True, blank=True
    )

    class Meta:
        db_table = "mediation_result"
        constraints = [
            m.CheckConstraint(
                condition=Q(basis__in=["AGREEMENT", "EXTERNAL", "WITHDRAWAL"]),
                name="mediation_result_ck0",
            ),
            m.CheckConstraint(condition=Q(allocation_host__gte=0), name="mediation_result_ck1"),
            m.CheckConstraint(condition=Q(allocation_renter__gte=0), name="mediation_result_ck2"),
            m.CheckConstraint(
                condition=~Q(basis="EXTERNAL") | Q(decision_file__isnull=False),
                name="mediation_result_ck3",
            ),
        ]


class MediationConsent(m.Model):
    result = m.ForeignKey("MediationResult", m.PROTECT, related_name="+", db_column="result_id")
    party = m.CharField(max_length=10)
    actor = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="actor_id")
    accepted = m.BooleanField()
    decided_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "mediation_consent"
        constraints = [
            m.CheckConstraint(condition=Q(party__in=["HOST", "RENTER"]), name="mediation_consent_ck0"),
            m.UniqueConstraint(fields=["result", "party"], name="mediation_consent_uq"),
        ]


class DisputeHold(m.Model):
    dispute = m.ForeignKey("DisputeCase", m.PROTECT, related_name="+", db_column="dispute_id")
    deposit_item = m.ForeignKey(
        "PaymentScheduleItem", m.PROTECT, related_name="+", db_column="deposit_item_id"
    )
    amount = m.BigIntegerField()
    status = m.CharField(max_length=20)
    created_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "dispute_hold"
        constraints = [
            m.CheckConstraint(condition=Q(amount__gt=0), name="dispute_hold_ck0"),
            m.CheckConstraint(
                condition=Q(status__in=["PENDING", "HELD", "RELEASING", "RELEASED", "FAILED"]),
                name="dispute_hold_ck1",
            ),
        ]


class HoldOperation(m.Model):
    hold = m.ForeignKey("DisputeHold", m.PROTECT, related_name="+", db_column="hold_id")
    operation_key = m.CharField(unique=True, max_length=120)
    kind = m.CharField(max_length=20)
    amount = m.BigIntegerField()
    status = m.CharField(max_length=20)
    psp_ref = m.CharField(null=True, blank=True, max_length=120)
    created_at = m.DateTimeField(default=now)
    resolved_at = m.DateTimeField(null=True, blank=True)
    result = m.ForeignKey(
        "MediationResult", m.PROTECT, related_name="+", db_column="result_id", null=True, blank=True
    )

    class Meta:
        db_table = "hold_operation"
        constraints = [
            m.CheckConstraint(condition=Q(kind__in=["HOLD", "RELEASE"]), name="hold_operation_ck0"),
            m.CheckConstraint(condition=Q(amount__gt=0), name="hold_operation_ck1"),
            m.CheckConstraint(
                condition=Q(status__in=["PENDING", "SUCCEEDED", "FAILED"]), name="hold_operation_ck2"
            ),
            m.UniqueConstraint(
                fields=["psp_ref"], condition=Q(psp_ref__isnull=False), name="hold_operation_part0"
            ),
        ]


class Review(m.Model):
    booking = m.ForeignKey("Booking", m.PROTECT, related_name="+", db_column="booking_id")
    author_org = m.ForeignKey("Organization", m.PROTECT, related_name="+", db_column="author_org_id")
    author = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="author_id")
    score = m.IntegerField()
    comment = m.TextField()
    status = m.CharField(max_length=20)
    created_at = m.DateTimeField(default=now)
    moderated_by = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="moderated_by", null=True, blank=True
    )
    moderation_reason = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "review"
        constraints = [
            m.CheckConstraint(condition=Q(status__in=["ACTIVE", "HIDDEN"]), name="review_ck0"),
            m.CheckConstraint(condition=Q(score__range=(1, 5)), name="review_ck1"),
            m.UniqueConstraint(fields=["booking", "author_org"], name="review_uq"),
        ]


class Notification(m.Model):
    event = m.ForeignKey("BusinessEvent", m.PROTECT, related_name="+", db_column="event_id")
    recipient = m.ForeignKey("identity.User", m.PROTECT, related_name="+", db_column="recipient_id")
    title = m.CharField(max_length=200)
    body = m.TextField()
    created_at = m.DateTimeField(default=now)
    read_at = m.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "notification"
        constraints = [
            m.UniqueConstraint(fields=["event", "recipient"], name="notification_uq"),
        ]
        indexes = [
            m.Index(fields=["recipient", "read_at", "created_at"], name="notification_ix0"),
        ]


class DeliveryAttempt(m.Model):
    notification = m.ForeignKey("Notification", m.PROTECT, related_name="+", db_column="notification_id")
    channel = m.CharField(max_length=10)
    attempt_no = m.IntegerField()
    request_key = m.CharField(unique=True, max_length=120)
    gateway_ref = m.CharField(null=True, blank=True, max_length=120)
    status = m.CharField(max_length=20)
    attempted_at = m.DateTimeField(default=now)
    error = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "delivery_attempt"
        constraints = [
            m.CheckConstraint(condition=Q(channel__in=["EMAIL", "SMS"]), name="delivery_attempt_ck0"),
            m.CheckConstraint(condition=Q(attempt_no__gt=0), name="delivery_attempt_ck1"),
            m.CheckConstraint(
                condition=Q(status__in=["PENDING", "SUCCEEDED", "FAILED"]), name="delivery_attempt_ck2"
            ),
            m.UniqueConstraint(
                fields=["notification", "channel", "attempt_no"], name="delivery_attempt_uq"
            ),
        ]


class FileAsset(m.Model):
    storage_key = m.CharField(unique=True, max_length=255)
    sha256 = m.CharField(max_length=64)
    mime_type = m.CharField(max_length=100)
    byte_size = m.BigIntegerField()
    uploaded_by = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="uploaded_by", null=True, blank=True
    )
    uploaded_at = m.DateTimeField(default=now)

    class Meta:
        db_table = "file_asset"
        constraints = [
            m.CheckConstraint(condition=Q(byte_size__gt=0), name="file_asset_ck0"),
        ]


class BusinessEvent(m.Model):
    event_key = m.CharField(unique=True, max_length=120)
    object_type = m.CharField(max_length=40)
    object_id = m.BigIntegerField()
    event_type = m.CharField(max_length=50)
    actor = m.ForeignKey(
        "identity.User", m.PROTECT, related_name="+", db_column="actor_id", null=True, blank=True
    )
    occurred_at = m.DateTimeField(default=now)
    payload = m.JSONField()
    processed_at = m.DateTimeField(null=True, blank=True)
    next_attempt_at = m.DateTimeField(null=True, blank=True)
    attempts = m.IntegerField(default=0)

    class Meta:
        db_table = "business_event"
        constraints = [
            m.CheckConstraint(condition=Q(attempts__gte=0), name="business_event_ck0"),
        ]
        indexes = [
            m.Index(fields=["object_type", "object_id", "occurred_at"], name="business_event_ix0"),
            m.Index(
                fields=["next_attempt_at"],
                name="business_event_ix1",
                condition=Q(processed_at__isnull=True),
            ),
        ]


class StatusChangeLog(m.Model):
    event = m.OneToOneField("BusinessEvent", m.PROTECT, related_name="+", db_column="event_id")
    old_status = m.CharField(null=True, blank=True, max_length=32)
    new_status = m.CharField(max_length=32)
    reason = m.TextField(null=True, blank=True)

    class Meta:
        db_table = "status_change_log"
        constraints = [
            m.CheckConstraint(condition=~Q(old_status=F("new_status")), name="status_change_log_ck0"),
        ]


__all__ = [
    name
    for name, model in list(globals().items())
    if isinstance(model, type) and issubclass(model, m.Model) and model is not m.Model
]
