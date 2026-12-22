"""FR-033–039/044–046. One session per direction with immutable submissions."""

from datetime import timedelta
from hashlib import sha256
import secrets
from django.db.models import Q
from django.db import transaction
from django.contrib.auth import authenticate
from .models import *
from . import core as c, files, booking


def eligible(b, kind):
    if kind == "CHECK_IN":
        c.require(b.status == "CONFIRMED")
    else:
        c.require(kind == "CHECK_OUT" and b.status in ("IN_STORAGE", "TERMINATED"))
        c.require(
            HandoverSession.objects.filter(
                booking=b, kind="CHECK_IN", completed_at__isnull=False
            ).exists()
        )


@transaction.atomic
def propose(u, bid, kind, start, end):
    b = c.locked(bid)
    c.party(u, b, "handover", "RENTER")
    eligible(b, kind)
    c.require(
        start < end and end > c.now() and c.timezone.localdate(start) >= b.start_date,
        "Khung giờ không hợp lệ.",
    )
    if kind == "CHECK_OUT" and b.status != "TERMINATED":
        c.require(c.timezone.localdate(start) >= b.end_date, "Cần chấm dứt trước khi trả sớm.")
    s, _ = HandoverSession.objects.get_or_create(
        booking=b, kind=kind, defaults=dict(proposed_start=start, proposed_end=end, proposed_by=u)
    )
    reopen = (
        s.status in ("REJECTED_BY_HOST", "ESCALATED")
        and not DisputeCase.objects.filter(handover_session=s)
        .exclude(status__in=["RESOLVED", "CLOSED"])
        .exists()
    )
    c.require(
        reopen or s.status in (None, "EXPIRED") or (s.status == "ISSUED" and c.now() >= s.proposed_end)
    )
    if reopen:
        s.opened_at = s.opened_by = s.renter_present_at = None
        s.device_label = None
    if s.status == "ISSUED":
        c.change(s, "EXPIRED")
    s.proposed_start, s.proposed_end, s.proposed_by = start, end, u
    s.schedule_confirmed_at = s.schedule_confirmed_by = None
    s.save()
    c.event(s, "PROPOSED", u)
    return s


def session(u, sid, side=None):
    b = c.locked(HandoverSession.objects.get(pk=sid).booking_id)
    who = c.party(u, b, "handover", side)
    s = HandoverSession.objects.select_for_update().get(pk=sid, booking=b)
    eligible(b, s.kind)
    return s, b, who


@transaction.atomic
def issue(u, sid):
    s, b, who = session(u, sid)
    if s.status in ("REJECTED_BY_HOST", "ESCALATED"):
        c.require(
            not s.schedule_confirmed_at
            and not DisputeCase.objects.filter(handover_session=s)
            .exclude(status__in=["RESOLVED", "CLOSED"])
            .exists()
        )
    else:
        c.require(s.status in (None, "ISSUED", "EXPIRED"))
    c.require(c.now() < s.proposed_end)
    if not s.schedule_confirmed_at:
        c.allow(who == "HOST" and s.proposed_by != u)
        s.schedule_confirmed_by = u
        s.schedule_confirmed_at = c.now()
    if s.status != "ISSUED":
        c.change(s, "ISSUED", u)
    HandoverToken.objects.filter(session=s, consumed_at=None, revoked_at=None).update(revoked_at=c.now())
    token = secrets.token_urlsafe(24)
    HandoverToken.objects.create(
        session=s,
        token_hash=sha256(token.encode()).hexdigest(),
        issued_at=c.now(),
        expires_at=c.now() + timedelta(hours=b.parameter_version.qr_hours),
    )
    return token


@transaction.atomic
def open_session(u, sid, token, device):
    s, b, _ = session(u, sid, "HOST")
    c.require(
        s.status == "ISSUED" and s.proposed_start <= c.now() < s.proposed_end,
        "Chưa đến hoặc đã qua khung giờ.",
    )
    t = (
        HandoverToken.objects.select_for_update()
        .filter(
            session=s,
            revoked_at=None,
            consumed_at=None,
            expires_at__gt=c.now(),
            token_hash=sha256(token.encode()).hexdigest(),
        )
        .first()
    )
    c.require(t, "Mã đã dùng, bị thu hồi, hết hạn hoặc sai phiên.")
    t.consumed_at = s.opened_at = c.now()
    t.save()
    s.opened_by = u
    s.device_label = device[:100]
    c.change(s, "OPENED", u)


@transaction.atomic
def present(u, sid):
    s, b, _ = session(u, sid, "RENTER")
    c.require(s.status == "OPENED" and s.opened_by != u and not s.renter_present_at)
    s.renter_present_at = c.now()
    s.save()
    c.event(s, "PRESENT", u)


@transaction.atomic
def record(u, sid, rows, photos, checklist, note=""):
    s, b, _ = session(u, sid)
    c.require(
        s.status in ("OPENED", "DISCREPANCY", "PENDING_CONFIRMATION") and s.renter_present_at,
        "Chờ mở phiên và xác nhận có mặt.",
    )
    ids = set(CargoDeclarationLine.objects.filter(booking=b).values_list("id", flat=True))
    c.require(
        set(rows) == ids and ids and checklist.get("packaging"), "Thiếu kiểm tra bao bì hoặc dòng hàng."
    )
    if s.kind == "CHECK_OUT":
        c.require(checklist.get("returned") is True, "Cần trả toàn bộ.")
    c.require(len(photos) >= b.parameter_version.photo_min, "Chưa đủ số ảnh.")
    saving = []
    try:
        rev = HandoverRevision.objects.create(
            session=s,
            revision_no=HandoverRevision.objects.filter(session=s).count() + 1,
            created_by=u,
            checklist=dict(checklist, schema=1),
            notes=note,
            submitted_at=c.now(),
        )
        for lid, (qty, kg) in rows.items():
            line = HandoverLine(revision=rev, cargo_line_id=lid, quantity=qty, weight_kg=kg)
            line.full_clean()
            line.save()
        for photo in photos:
            a = files.upload(photo, u, True)
            saving.append(a)
            c.require(len({f.sha256 for f in saving}) == len(saving), "Ảnh trùng lặp.")
            HandoverEvidence.objects.create(revision=rev, file=a)
        if s.status != "PENDING_CONFIRMATION":
            c.change(s, "PENDING_CONFIRMATION", u)
        c.event(rev, "SUBMITTED", u)
        return rev
    except Exception:
        for f in saving:
            files.default_storage.delete(f.storage_key)
        raise


def confirm(u, rid, decision, password, note=""):
    c.allow(authenticate(username=u.email, password=password) == u)
    return _confirm(u, rid, decision, note)


@transaction.atomic
def _confirm(u, rid, decision, note):
    rev = HandoverRevision.objects.get(pk=rid)
    s, b, who = session(u, rev.session_id)
    c.require(
        s.status == "PENDING_CONFIRMATION"
        and HandoverRevision.objects.filter(session=s).latest("revision_no") == rev,
        "Phiên bản đã đổi.",
    )
    c.require(decision == "ACCEPT" or decision in ("RESERVE", "REJECT") and note.strip(), "Cần lý do.")
    votes = HandoverConfirmation.objects.filter(revision=rev)
    c.require(not votes.filter(Q(party=who) | Q(confirmed_by=u)).exists(), "Đã xác nhận.")
    for e in HandoverEvidence.objects.filter(revision=rev):
        files.read(e.file)
    HandoverConfirmation.objects.create(
        revision=rev, confirmed_by=u, party=who, decision=decision, reservation_note=note
    )
    if decision == "REJECT":
        return c.change(s, "DISCREPANCY", u, note)
    if votes.count() < 2:
        return
    s.completed_at = c.now()
    c.change(
        s, "CONFIRMED_WITH_RESERVATION" if votes.filter(decision="RESERVE").exists() else "CONFIRMED", u
    )
    if s.kind == "CHECK_IN":
        return c.change(b, "IN_STORAGE", u)
    c.require(rev.checklist["returned"] and (b.status == "TERMINATED" or c.today() >= b.end_date))
    b.checked_out_at = c.now()
    b.claim_deadline = b.checked_out_at + timedelta(hours=b.parameter_version.claim_hours)
    booking.release(b)
    k = Contract.objects.get(booking=b)
    if k.status == "ACTIVE":
        k.ended_at = c.now()
        c.change(k, "EXPIRED", u)
    c.change(b, "CHECKED_OUT", u)


@transaction.atomic
def reject(u, sid, note):
    from . import cases

    s, b, _ = session(u, sid, "HOST")
    c.require(s.kind == "CHECK_IN" and s.status == "DISCREPANCY" and note)
    c.change(s, "REJECTED_BY_HOST", u, note)
    cases.dispute(
        u,
        b.pk,
        note,
        0,
        session=s,
        item=PaymentScheduleItem.objects.get(booking=b, kind="RENT", sequence_no=1),
    )


@transaction.atomic
def escalate(u, sid, note):
    from . import cases

    s, b, _ = session(u, sid)
    c.party(u, b)
    c.require(s.status == "DISCREPANCY" and note.strip())
    c.change(s, "ESCALATED", u, note)
    first = (
        PaymentScheduleItem.objects.get(booking=b, kind="RENT", sequence_no=1)
        if s.kind == "CHECK_IN"
        else None
    )
    return cases.dispute(u, b.pk, note, 0, session=s, item=first)
