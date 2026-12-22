from datetime import timedelta
from unittest.mock import patch
from io import BytesIO
from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.exceptions import ValidationError, PermissionDenied
from django.db import transaction
from .test_booking import Journey
from market import (
    core as c,
    matching,
    settlement as s,
    handover as h,
    provider as p,
    cases,
    jobs,
    booking,
    files,
)
from market.models import *


def image(i):
    buf = BytesIO()
    Image.new("RGB", (3, 3), (i, 50, 60)).save(buf, format="PNG")
    return SimpleUploadedFile(f"{i}.png", buf.getvalue(), "image/png")


def advance(n=3):
    for _ in range(n):
        jobs.tick()


class Operations(Journey):
    def transfer(self, b, kind="CHECK_IN", checks=False):
        b.refresh_from_db()
        before = b.status
        t = c.now()
        session = h.propose(self.renter, b.pk, kind, t, t + timedelta(minutes=30))
        sid = session.pk
        token = h.issue(self.host, sid)
        if checks:
            with (
                patch("market.core.now", return_value=t + timedelta(hours=25)),
                self.assertRaises(ValidationError),
            ):
                h.open_session(self.staff, sid, token, "PC")
            token2 = h.issue(self.renter, sid)
            with self.assertRaises(ValidationError):
                h.open_session(self.host, sid, token, "PC")
            token = token2
        h.open_session(self.staff, sid, token, "PC")
        h.present(self.renter, sid)
        lines = {l.pk: (1, 3) for l in CargoDeclarationLine.objects.filter(booking=b)}

        def save(n=3):
            return h.record(
                self.staff, sid, lines, [image(i) for i in range(n)], dict(packaging="ok", returned=True)
            )

        if checks:
            with self.assertRaises(ValidationError):
                h.open_session(self.staff, sid, token, "PC")
            with self.assertRaises(ValidationError):
                save(2)
            with self.assertRaises(ValidationError):
                h.record(self.staff, sid, lines, [image(1)] * 3, dict(packaging="ok"))
            old = save()
            h.confirm(self.staff, old.pk, "ACCEPT", self.password)
        r = save()
        if checks:
            with self.assertRaises(ValidationError):
                h.confirm(self.renter, old.pk, "ACCEPT", self.password)
            with self.assertRaises(PermissionDenied):
                h.confirm(self.staff, r.pk, "ACCEPT", "wrong")
        h.confirm(self.staff, r.pk, "ACCEPT", self.password)
        b.refresh_from_db()
        self.assertEqual(b.status, before)
        h.confirm(self.renter, r.pk, "RESERVE", self.password, "Lưu ý")
        b.refresh_from_db()
        self.assertEqual(b.status, "IN_STORAGE" if kind == "CHECK_IN" else "CHECKED_OUT")

    def returned(self):
        self.listing.daily_rate = 200000
        self.listing.save()
        b = self.confirmed(area=100)
        self.transfer(b)
        with patch("market.core.now", return_value=c.now() + timedelta(days=1)):
            self.transfer(b, "CHECK_OUT")
        return b

    def test_it05_08(self):
        b = self.confirmed()
        self.transfer(b, checks=True)
        later = c.now() + timedelta(days=1)

        def free():
            return matching.occupancy(b.listing, b.end_date, b.end_date + timedelta(days=2))[0]

        self.assertEqual(free(), 100)
        with patch("market.core.now", return_value=later):
            self.assertEqual(free(), 40)
            self.transfer(b, "CHECK_OUT")
            self.assertEqual(free(), 100)

    def test_it09(self):
        b = self.confirmed(area=100, days=35)
        self.transfer(b)
        advance()
        with patch("market.core.now", return_value=c.now() + timedelta(days=31)):
            jobs.tick()
            a = p.collect(self.renter, PaymentScheduleItem.objects.get(sequence_no=2).pk)
            p.paid(a.pk, *p.simulate(a))
            advance()
        for kind, amount in (("PAYOUT_FEE", 1750000), ("PAYOUT_HOST", 15750000)):
            self.assertEqual(
                booking.total(FinancialObligation.objects.filter(status="SETTLED", kind=kind)), amount
            )

    def test_it10(self):
        self.listing.daily_rate = 200000
        self.listing.save()
        b = self.confirmed(area=100, delay=5)
        booking.cancel(self.renter, b.pk, "Hủy")
        advance()
        rev = CommissionRevision.objects.get()
        self.assertEqual((rev.fee, rev.host_net), (400000, 3600000))

    def test_it11(self):
        b = self.returned()
        advance()
        with transaction.atomic():
            c.locked(b.pk)
            booking.refund(PaymentScheduleItem.objects.get(kind="RENT"), 5000000, "adjust")
        advance()
        self.assertEqual(CommissionRecord.objects.get().status, "ADJUSTED")
        for kind, amount in (("RECOVER_FEE", 500000), ("RECOVER_HOST", 4500000)):
            self.assertEqual(FinancialObligation.objects.get(kind=kind, status="SETTLED").amount, amount)
        self.assertEqual(CommissionRevision.objects.last().net_rent, 15000000)

    def test_it12(self):
        b = self.returned()
        cases.incident(self.host, b.pk, "Móp")
        self.assertFalse(DisputeBlock.objects.exists())
        with patch("market.core.now", return_value=b.claim_deadline - timedelta(seconds=1)):
            for i in range(2):
                d = cases.dispute(self.host, b.pk, "Kiểm tra", 12000000, image(i))
                cases.assign(self.support, d.pk, "Có ảnh")
        self.assertEqual(booking.total(DisputeHold.objects.all()), 20000000)
        with patch("market.core.now", return_value=b.claim_deadline):
            with self.assertRaises(ValidationError):
                cases.dispute(self.host, b.pk, "Muộn", 1)
            advance()
            self.assertFalse(FinancialObligation.objects.filter(kind="REFUND").exists())

    def test_it13(self):
        b = self.returned()
        d = cases.dispute(self.host, b.pk, "Móp", 5000000, image(9))
        cases.assign(self.support, d.pk, "Ảnh")
        advance()
        with patch("market.core.now", return_value=b.claim_deadline):
            s.evaluate(b.pk)
            refund = FinancialObligation.objects.get(kind="REFUND")
            self.assertEqual(refund.amount, 15000000)
            a = p.start(refund)
            p.paid(a.pk, *p.simulate(a, False))
            advance()
            b.refresh_from_db()
            self.assertEqual(b.status, "CHECKED_OUT")
            r = cases.mediate(self.support, d.pk, 2000000, "Đề xuất")
            cases.consent(self.renter, r.pk)
            d.refresh_from_db()
            self.assertEqual(d.status, "MEDIATION")
            cases.consent(self.host, r.pk)
            s.retry(self.finance, refund.pk)
            advance(5)
            b.refresh_from_db()
            self.assertEqual(b.status, "COMPLETED")
            self.assertEqual(
                booking.total(FinancialObligation.objects.filter(kind="REFUND", status="SETTLED")),
                18000000,
            )
            self.assertEqual(FinancialObligation.objects.get(kind="COMPENSATION").amount, 2000000)
