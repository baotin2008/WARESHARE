import secrets, tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from unittest.mock import patch
from django.db import connections
from django.test import TransactionTestCase, override_settings
from django.core.exceptions import PermissionDenied, ValidationError
from market.management.commands.seed_demo import seed
from market import core as c, booking as flow, provider as p, matching as m, jobs
from market.models import *
from identity.models import User
from .test_foundation import Demo


def demand(area=60, delay=0, days=1, group="G1"):
    start = c.today() + timedelta(days=delay)
    return dict(
        start=str(start),
        end=str(start + timedelta(days=days)),
        area=str(area),
        profile="BALANCED",
        region="TP. Hồ Chí Minh",
        lines=[
            dict(
                group=group,
                excluded=True,
                description="Bao",
                packaging="Thùng",
                unit="kiện",
                quantity="1",
                weight="3",
                value=2000,
            )
        ],
    )


class Journey(Demo):
    def accepted(self, **kwargs):
        b = flow.request(self.renter, self.org, self.listing.pk, demand(**kwargs))
        self.assertFalse(CapacityReservation.objects.filter(booking=b).exists())
        b = flow.respond(self.host, b.pk, "ACCEPTED")
        self.assertEqual(b.status, "ACCEPTED")
        return b

    def signed(self, b):
        doc = AgreementDocument.objects.get(contract__booking=b, amendment=None)
        flow.draft(doc.pk)
        for u in (self.host, self.renter):
            a = p.sign(u, doc.pk)
            data = p.simulate(a)
            p.signed(a.pk, *data)
            p.signed(a.pk, *data)
        return doc

    def pay(self, b):
        for i in PaymentScheduleItem.objects.filter(booking=b, sequence_no=1):
            a = p.collect(self.renter, i.pk)
            p.paid(a.pk, *p.simulate(a))
        b.refresh_from_db()
        self.assertEqual(b.status, "CONFIRMED")
        return b

    def confirmed(self, **kw):
        b = self.accepted(**kw)
        self.signed(b)
        return self.pay(b)


class BookingChecks(Journey):
    def test_it01(self):
        Organization.objects.filter(pk=self.org.pk).update(status="PENDING_VERIFICATION")
        with self.assertRaises(PermissionDenied):
            flow.request(self.renter, self.org, self.listing.pk, demand())
        Organization.objects.filter(pk=self.org.pk).update(status="VERIFIED")
        b = self.accepted()
        with self.assertRaises(PermissionDenied):
            c.party(self.other, b)
        with self.assertRaises(PermissionDenied):
            p.sign(self.staff, AgreementDocument.objects.first().pk)

    def test_it02(self):
        q = demand()
        q["lines"][0]["excluded"] = False
        with self.assertRaisesMessage(ValidationError, "X-EXCL"):
            m.search(self.renter, self.org, q)
        q = demand(group="G2")
        q["lines"] += demand(group="G4")["lines"]
        cv = c.current(CompatibilityVersion)
        for x, reason in [
            (q, "X-COMPAT"),
            (demand(group="G3"), "X-TEMP"),
            (dict(demand(), radius=2, lat=0, lon=0), "X-GEO"),
            (dict(demand(), certs=["FROZEN"]), "X-CERT"),
            (demand(days=366), "X-TERM"),
            (demand(delay=731), "X-DATE"),
            (demand(area=101), "X-CAP"),
        ]:
            self.assertIn(reason, m.check(self.listing, x, self.org, cv)[0])
        rows, _ = m.search(self.renter, self.org, demand())
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["scores"]["price"], 1)
        b = flow.request(self.renter, self.org, self.listing.pk, demand())
        ListingCargoPolicy.objects.filter(listing=self.listing, cargo_group__code="G1").update(
            policy="REJECT"
        )
        self.assertEqual(flow.respond(self.host, b.pk, "ACCEPTED").status, "REJECTED")
        self.assertIn(
            "X-CARGO", MatchCheckResult.objects.get(booking=b, stage="ACCEPT").filter_results["excluded"]
        )
        self.listing.status = "PAUSED"
        self.assertIn("X-STATUS", m.check(self.listing, demand(), self.org, cv)[0])
        WarehouseDocument.objects.filter(warehouse=self.listing.warehouse).update(valid_until=c.today())
        self.assertIn("X-CERT", m.check(self.listing, demand(days=2), self.org, cv)[0])

    def test_it03(self):
        self.accepted(delay=1, days=10)
        self.accepted(delay=16, days=15)
        self.assertEqual(m.occupancy(self.listing, c.today(), c.today() + timedelta(days=31))[0], 40)
        self.accepted(area=40, days=31)

    def test_it06_and_09(self):
        b = self.accepted(area=100, days=35)
        self.assertEqual(
            list(
                PaymentScheduleItem.objects.filter(booking=b)
                .order_by("id")
                .values_list("amount", flat=True)
            ),
            [15000000, 15000000, 2500000],
        )
        pv = c.current(ParameterVersion)
        pv.id = None
        pv.version_no = 2
        pv.effective_at = c.now()
        pv.commission_pct = 30
        pv.save()
        self.signed(b)
        b.refresh_from_db()
        self.assertEqual((b.status, b.parameter_version.commission_pct), ("ACCEPTED", 10))
        self.pay(b)

    def test_it07(self):
        b = self.accepted()
        self.signed(b)
        i = PaymentScheduleItem.objects.get(booking=b, kind="DEPOSIT")
        a = p.collect(self.renter, i.pk)
        self.assertEqual(p.collect(self.renter, i.pk), a)
        data, sig = p.simulate(a)
        with self.assertRaises(PermissionDenied):
            p.paid(a.pk, data, "bad")
        p.paid(a.pk, *p.simulate(a, amount=3))
        self.assertTrue(ReconciliationRecord.objects.filter(result="MISMATCH").exists())
        with patch("market.core.now", return_value=b.hold_deadline):
            for _ in range(10):
                p.paid(a.pk, data, sig)
        b.refresh_from_db()
        self.assertEqual(b.status, "EXPIRED")
        self.assertEqual(FinancialObligation.objects.get(kind="REFUND").amount, i.amount)
        jobs.tick()
        i.refresh_from_db()
        self.assertEqual(i.status, "REFUNDED")

    def test_it10(self):
        self.listing.daily_rate = 200000
        self.listing.save()
        b = self.confirmed(area=100, delay=5)
        flow.cancel(self.renter, b.pk, "Hủy")
        jobs.tick()
        self.assertEqual(
            flow.total(FinancialObligation.objects.filter(kind="REFUND", status="SETTLED")), 36000000
        )


class Race(TransactionTestCase):
    def test_it04(self):
        with tempfile.TemporaryDirectory() as tmp, override_settings(MEDIA_ROOT=tmp):
            seed(secrets.token_urlsafe(16))
        u = User.objects.get(email="renter@demo.invalid")
        h = User.objects.get(email="host@demo.invalid")
        o = Organization.objects.get(enterprise_code="DEMO-RENTER")

        def ask(i):
            return flow.request(u, o, SpaceListing.objects.first().pk, demand(delay=i))

        b = ask(0)
        with patch("market.booking.schedule", side_effect=RuntimeError), self.assertRaises(RuntimeError):
            flow.respond(h, b.pk, "ACCEPTED")
        b.refresh_from_db()
        self.assertEqual(b.status, "REQUESTED")
        self.assertFalse(
            CapacityReservation.objects.exists()
            or Contract.objects.exists()
            or MatchCheckResult.objects.filter(stage="ACCEPT").exists()
        )

        def race(pk):
            try:
                barrier.wait(10)
                return flow.respond(h, pk, "ACCEPTED").status
            finally:
                connections.close_all()

        with ThreadPoolExecutor(2) as executor:
            for n in range(20):
                barrier = Barrier(2)
                self.assertEqual(
                    sorted(executor.map(race, [ask(n).pk, ask(n).pk])), ["ACCEPTED", "REJECTED"]
                )


class CatalogChecks(Demo):
    def test_registration(self):
        from market import catalog
        from django.core.files.uploadedfile import SimpleUploadedFile

        user = User(email="sample@demo.invalid", full_name="Demo")
        user.set_password(self.password)
        o = catalog.register(
            user,
            dict(legal_name="Demo", enterprise_code="SIM4", address="Demo", representative_name="Demo"),
            ["RENTER"],
        )
        self.assertFalse(c.approved(o, "RENTER"))
        with self.assertRaises(PermissionDenied):
            catalog.verify(self.staff, o, "VERIFIED", "")
        with self.assertRaises(ValidationError):
            catalog.verify(self.admin, o, "VERIFIED", "")
        catalog.submit_org(user, o, SimpleUploadedFile("a.pdf", b"%PDF-1.4\n%%EOF", "application/pdf"))
        catalog.verify(self.admin, o, "VERIFIED", "OK")
        o.refresh_from_db()
        self.assertTrue(c.approved(o, "RENTER"))
