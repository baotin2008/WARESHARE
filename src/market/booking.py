"""BR-03..23, FR-019..032/042/051. Commands own the listing lock before booking."""

from datetime import datetime, timedelta
from decimal import Decimal
from io import BytesIO
from textwrap import wrap
from django.db import transaction
from django.db.models import Q, Sum
from django.utils import timezone
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
from .models import *
from . import core as c, matching, files


def snapshot(b, q, stage, amendment=None):
    version = c.current(CompatibilityVersion)
    failures, free, distance = matching.check(
        b.listing, q, b.renter_org, version, b if amendment else None
    )
    profile = RankingProfile.objects.get(
        parameter_version=c.current(ParameterVersion), code=q["profile"]
    )
    review_min = (
        b.parameter_version.review_min
        if b.parameter_version_id
        else profile.parameter_version.review_min
    )
    reputation = matching.reputation(b.listing.warehouse.organization, "HOST", review_min)
    MatchCheckResult.objects.create(
        booking=b,
        compatibility_version=version,
        ranking_profile=profile,
        amendment=amendment,
        stage=stage,
        checked_at=c.now(),
        passed=not failures,
        input_snapshot=dict(
            q,
            schema=1,
            checked_daily_rate=b.accepted_daily_rate or b.listing.daily_rate,
            checked_deposit=b.accepted_deposit or b.listing.deposit_override,
        ),
        ranking_snapshot={"schema": 1, "host_reputation": str(reputation), "profile": profile.code},
        filter_results={
            "schema": 1,
            "C0": True,
            "excluded": failures,
            "free": str(free),
            "km": str(distance),
            "host_reputation": str(reputation),
        },
    )
    return failures


@transaction.atomic
def request(u, org, lid, q):
    l = SpaceListing.objects.select_for_update().get(pk=lid)
    org = Organization.objects.get(pk=org.pk)
    c.allow(c.capable(u, "trade", org) and c.approved(org, "RENTER"))
    start, end, area = matching.validate(q)
    c.require(start >= c.today(), "X-DATE")
    b = c.change(
        Booking(
            listing=l,
            renter_org=org,
            requested_by=u,
            start_date=start,
            end_date=end,
            original_end_date=end,
            area_m2=area,
            requested_at=c.now(),
            response_deadline=c.now() + timedelta(hours=c.current(ParameterVersion).response_hours),
        ),
        "REQUESTED",
        u,
        initial=True,
    )
    for i, r in enumerate(q["lines"], 1):
        line = CargoDeclarationLine(
            booking=b,
            line_no=i,
            cargo_group=CargoGroup.objects.get(code=r["group"]),
            description=r["description"],
            packaging=r["packaging"],
            unit=r["unit"],
            weight_kg=r["weight"],
            quantity=r["quantity"],
            declared_value=r["value"],
            hs_code=r.get("hs"),
            excluded_confirmed=r["excluded"],
            temp_min=r.get("low"),
            temp_max=r.get("high"),
        )
        line.full_clean()
        line.save()
    errors = snapshot(b, q, "REQUEST")
    c.require(not errors, ", ".join(errors))
    return b


def need(b):
    return MatchCheckResult.objects.get(booking=b, stage="REQUEST").input_snapshot


def obligation(item, kind, amount, key, hold=None):
    if not amount:
        return None
    op, _ = FinancialObligation.objects.get_or_create(
        business_key=f"{item.pk}:{kind}:{key}",
        defaults=dict(schedule_item=item, kind=kind, amount=amount, status="OPEN", dispute_hold=hold),
    )
    c.require(op.amount == amount and op.schedule_item_id == item.pk)
    return op


def schedule(b, rows, amendment=None):
    offset = PaymentScheduleItem.objects.filter(booking=b, kind="RENT").count()

    def add(kind, i, amount, a=None, z=None):
        first = i == 1 and not amendment
        due = b.hold_deadline if first else timezone.make_aware(datetime.combine(a, datetime.min.time()))
        item = c.change(
            PaymentScheduleItem(
                booking=b,
                amendment=amendment,
                kind=kind,
                period_start=a,
                period_end=z,
                sequence_no=i,
                amount=amount,
                due_at=due,
            ),
            "DUE" if first or due <= c.now() else "SCHEDULED",
            initial=True,
        )
        obligation(item, "COLLECT", amount, "full")

    if not amendment:
        add("DEPOSIT", 1, b.accepted_deposit)
    for i, (a, z, amount) in enumerate(rows, offset + 1):
        add("RENT", i, amount, a, z)


@transaction.atomic
def respond(u, bid, action, note=""):
    b = c.locked(bid)
    c.party(u, b, side="RENTER" if action == "WITHDRAWN" else "HOST")
    c.require(b.status == "REQUESTED")
    if expire(b):
        return b
    if action == "REJECTED":
        c.require(note.strip(), "Cần lý do từ chối.")
    if action in ("REJECTED", "WITHDRAWN"):
        return c.change(b, action, u, note)
    c.require(action == "ACCEPTED")
    errors = snapshot(b, need(b), "ACCEPT")
    if errors:
        return c.change(b, "REJECTED", u, ", ".join(errors))
    p = b.parameter_version = c.current(ParameterVersion)
    b.accepted_daily_rate = b.listing.daily_rate
    rows = list(
        matching.periods(b.start_date, b.end_date, p.period_days, b.accepted_daily_rate, b.area_m2)
    )
    b.accepted_deposit = b.listing.deposit_override or rows[0][-1]
    b.accepted_at = c.now()
    if expire(b):
        return b
    b.hold_deadline = b.accepted_at + timedelta(hours=p.hold_hours)
    c.change(b, "ACCEPTED", u)
    CapacityReservation.objects.create(
        booking=b,
        status="HELD",
        hold_until=b.hold_deadline,
        start_date=b.start_date,
        end_date=b.end_date,
    )
    contract = c.change(Contract(booking=b), "DRAFT", u, initial=True)
    doc = AgreementDocument.objects.create(contract=contract, template=c.current(ContractTemplate))
    schedule(b, rows)
    c.event(doc, "GENERATE", u)
    return b


def pdf(doc, signed=False):
    b = doc.contract.booking
    p = b.parameter_version
    a = doc.amendment
    start, end = (a.old_end, a.proposed_end) if a else (b.start_date, b.original_end_date)
    buf = BytesIO()
    font = Path(__file__).with_name("fonts") / "DejaVuSans.ttf"
    pdfmetrics.registerFont(TTFont("WS", str(font)))
    canvas = Canvas(buf, pagesize=(595, 842))
    lines = [
        "WARESHARE   /   SIMULATION   •   Không có giá trị pháp lý",
        f"{'PHỤ LỤC' if a else 'HỢP ĐỒNG'} #{doc.pk}  ·  Booking #{b.pk}  ·  Mẫu v{doc.template.version_no}",
        f"Host: {b.listing.warehouse.organization.legal_name}",
        f"Renter: {b.renter_org.legal_name}",
        f"Kho #{b.listing.warehouse_id}, vùng {b.listing.zone_code}, {b.area_m2} m²",
        doc.template.body.format(rate=b.accepted_daily_rate, start=start, end=end),
        f"Cọc {b.accepted_deposit} VND. Phí Host {p.commission_pct}% trên tiền thuê thực nhận.",
        f"Cấu hình v{p.version_no}. Yêu cầu sau trả kho trong {p.claim_hours} giờ.",
        f"Hủy trước ngày bắt đầu: từ {p.cancel_days_1} ngày giữ {p.cancel_pct_1}%, từ {p.cancel_days_2} ngày giữ {p.cancel_pct_2}%, còn lại {p.cancel_pct_3}% kỳ đầu.",
    ]
    for x, y, amt in matching.periods(start, end, p.period_days, b.accepted_daily_rate, b.area_m2):
        lines.append(f"{x} – trước {y}   ·   {amt:,} VND")
    if signed:
        lines.append("SHA-256 bản dự thảo: " + doc.draft_file.sha256)
        lines.extend(
            f"{s.party} #{s.signer_id} · {s.provider_event_ref}"
            for s in SignatureEvent.objects.filter(document=doc, status="SUCCEEDED")
        )
    y = 790
    for line in lines:
        for chunk in wrap(line, 76):
            if y < 55:
                canvas.showPage()
                y = 790
            canvas.setFont("WS", 10)
            canvas.drawString(40, y, chunk)
            y -= 18
        y -= 5
    canvas.save()
    return files.store(buf.getvalue(), "application/pdf")


@transaction.atomic
def draft(did):
    doc = AgreementDocument.objects.get(pk=did)
    b = c.locked(doc.contract.booking_id)
    doc = AgreementDocument.objects.select_for_update().get(pk=did)
    if doc.draft_file_id or expire(b):
        return
    if not doc.amendment_id:
        if doc.contract.status != "DRAFT":
            return
        c.change(doc.contract, "AWAITING_SIGNATURES")
    doc.draft_file = pdf(doc)
    doc.save()


def release(b):
    CapacityReservation.objects.filter(booking=b, status__in=["HELD", "COMMITTED"]).update(
        status="RELEASED", released_at=c.now()
    )


def total(ops):
    return ops.aggregate(n=Sum("amount"))["n"] or 0


def refund(item, amount, key, hold=None):
    if not amount:
        return
    ops = FinancialObligation.objects.filter(schedule_item=item).exclude(status="CANCELLED")
    used = ops.filter(kind__in=["REFUND", "COMPENSATION"]).exclude(
        business_key=f"{item.pk}:REFUND:{key}"
    )
    c.require(
        0 < amount <= total(ops.filter(kind="COLLECT", status="SETTLED")) - total(used),
        "Vượt hạn mức hoàn.",
    )
    return obligation(item, "REFUND", amount, key, hold)


def void(b, status, actor=None, why="", pct=0):
    confirmed = b.status == "CONFIRMED"
    c.change(b, status, actor, why)
    release(b)
    k = Contract.objects.get(booking=b)
    k.ended_at = c.now()
    c.change(k, "TERMINATED" if confirmed else "CANCELLED", actor, why)
    for item in PaymentScheduleItem.objects.select_for_update().filter(booking=b).order_by("pk"):
        if item.status == "PAID":
            retained = (
                matching.money(item.amount * Decimal(pct) / 100)
                if item.kind == "RENT" and item.sequence_no == 1
                else 0
            )
            refund(item, item.amount - retained, "void")
        elif item.status in ("SCHEDULED", "DUE", "OVERDUE"):
            FinancialObligation.objects.filter(schedule_item=item, kind="COLLECT", status="OPEN").update(
                status="CANCELLED"
            )
            c.change(item, "CANCELLED", actor)
    return b


def expire(b):
    if b.status == "REQUESTED" and c.now() >= b.response_deadline:
        c.change(b, "EXPIRED")
        return True
    if b.status == "ACCEPTED" and c.now() >= b.hold_deadline:
        void(b, "EXPIRED")
        return True
    return False


@transaction.atomic
def cancel(u, bid, note):
    b = c.locked(bid)
    side = c.party(u, b)
    if expire(b):
        return b
    c.require(note and b.status in ("ACCEPTED", "CONFIRMED"))
    days = (b.start_date - c.today()).days
    c.require(b.status == "ACCEPTED" or days > 0, "Cần thỏa thuận hai bên qua Support.")
    p = b.parameter_version
    pct = (
        0
        if side == "HOST" or b.status == "ACCEPTED"
        else (
            p.cancel_pct_1
            if days >= p.cancel_days_1
            else p.cancel_pct_2
            if days >= p.cancel_days_2
            else p.cancel_pct_3
        )
    )
    BookingChange.objects.create(
        booking=b,
        requested_by=u,
        change_type="CANCEL",
        reason=note,
        status="EXECUTED",
        decided_at=c.now(),
    )
    return void(b, "CANCELLED", u, note, pct)


@transaction.atomic
def insurance(u, bid, form):
    b = c.locked(bid)
    c.party(u, b)
    c.require(b.status in ("ACCEPTED", "CONFIRMED", "IN_STORAGE"))
    obj = form.save(commit=False)
    obj.submitted_by = u
    obj.contract = Contract.objects.get(booking=b)
    obj.full_clean()
    if form.cleaned_data.get("attachment"):
        obj.file = files.upload(form.cleaned_data["attachment"], u)
    obj.save()
    c.event(obj, "INSURANCE_REFERENCE", u)
