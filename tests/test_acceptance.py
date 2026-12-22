"""Acceptance and negative tests grouped by use case. See docs/acceptance.md."""

from datetime import timedelta
from decimal import Decimal
from unittest.mock import patch
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import transaction
from market import (
    core as c,
    booking as f,
    provider as p,
    support,
    catalog,
    changes,
    cases,
    files,
    handover as h,
    settlement,
    matching as m,
    jobs,
)
from market.models import *
from .test_booking import Journey, demand
from .test_settlement import advance, image, Operations as TransferScenarios
from .test_ui import search_form

transfer_method = TransferScenarios.transfer
del TransferScenarios


class Acceptance(Journey):
    transfer = transfer_method

    def test_listing(self):
        w = self.listing.warehouse
        attrs = {k: getattr(w, k) for k in ("name", "address", "region_code", "latitude", "longitude")}
        attrs["name"] = "Demo #4"
        with self.assertRaises(PermissionDenied):
            catalog.update_warehouse(self.renter, self.org, w.pk, attrs)
        catalog.update_warehouse(
            self.host, self.host_org, w.pk, attrs, image(4), c.today() + timedelta(days=8)
        )
        w.refresh_from_db()
        self.assertEqual(w.name, "Demo #4")
        attrs = dict(
            zone_code="B",
            zone_description="B",
            capacity_m2=50,
            available_from=c.today(),
            available_to=c.today() + timedelta(days=10),
            min_days=1,
            max_days=8,
            daily_rate=2000,
        )

        def publish(**kw):
            return catalog.publish(
                self.host, w, dict(attrs, **kw), list(CargoGroup.objects.all()), [], []
            )

        for bad in [dict(daily_rate=0), dict(available_to=c.today()), dict(capacity_m2=-4)]:
            with self.assertRaises(ValidationError):
                publish(**bad)
        l = publish()

        def count():
            return len(m.search(self.renter, self.org, demand(area=25))[0])

        self.assertEqual(count(), 0)
        catalog.listing_action(self.host, l.pk, "SUBMIT")
        with self.assertRaises(ValidationError):
            catalog.listing_action(self.admin, l.pk, "REJECT")
        catalog.listing_action(self.admin, l.pk, "REJECT", "Thiếu thông tin")
        catalog.revise(self.host, self.host_org, l.pk, dict(zone_description="Đã bổ sung"))
        self.assertEqual(SpaceListing.objects.get(pk=l.pk).status, "DRAFT")
        catalog.listing_action(self.host, l.pk, "SUBMIT")
        catalog.listing_action(self.admin, l.pk, "APPROVE", "Hợp lệ")
        self.assertEqual(count(), 1)
        catalog.listing_action(self.host, l.pk, "PAUSE")
        self.assertEqual(count(), 0)
        catalog.listing_action(self.host, l.pk, "RESUME")
        self.listing = l
        b = self.accepted(area=25)
        with self.assertRaises(ValidationError):
            catalog.listing_action(self.host, l.pk, "CLOSE")
        catalog.revise(self.host, self.host_org, l.pk, dict(daily_rate=3000))
        b.refresh_from_db()
        self.assertEqual(b.accepted_daily_rate, 2000)
        self.assertEqual(count(), 0)
        catalog.listing_action(self.admin, l.pk, "APPROVE", "OK")
        with patch("market.core.now", return_value=c.now() + timedelta(days=731)):
            jobs.tick()
            l.refresh_from_db()
            self.assertEqual(l.status, "SUSPENDED")
            self.client.force_login(self.host)
            self.assertEqual(self.client.get(f"/booking/{b.pk}/").status_code, 200)

    def test_guard(self):
        b = self.accepted()
        with self.assertRaises(PermissionDenied):
            support.staff(self.other, self.host_org, self.staff.email, False)
        catalog.verify(self.admin, self.host_org, "SUSPENDED", "Kiểm tra")
        with self.assertRaises(ValidationError):
            f.request(self.renter, self.org, self.listing.pk, demand(area=10))
        self.signed(b)
        self.pay(b)
        catalog.verify(self.admin, self.host_org, "VERIFIED", "Đã kiểm tra")
        with self.assertRaises(PermissionDenied):
            f.request(self.host, self.host_org, self.listing.pk, demand(area=10))
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(f"/listing/{self.listing.pk}/edit/").status_code, 403)

    def test_request(self):
        for decision, user in [("WITHDRAWN", self.renter), ("REJECTED", self.host)]:
            b = f.request(self.renter, self.org, self.listing.pk, demand())
            with self.assertRaises(ValidationError):
                h.propose(self.renter, b.pk, "CHECK_IN", c.now(), c.now() + timedelta(hours=1))
            self.assertEqual(f.respond(user, b.pk, decision, "Lý do").status, decision)
            self.assertFalse(CapacityReservation.objects.exists())
        b = self.accepted(delay=4)
        with self.assertRaises(ValidationError):
            f.respond(self.renter, b.pk, "WITHDRAWN")
        doc = AgreementDocument.objects.get()
        support.template(self.admin, "{rate} · {start} – {end}")
        f.draft(doc.pk)
        doc.refresh_from_db()
        self.assertEqual(doc.template.version_no, 1)
        i = PaymentScheduleItem.objects.get(kind="RENT")
        with self.assertRaises(ValidationError):
            p.collect(self.renter, i.pk)
        a = p.sign(self.host, doc.pk)
        data, signature = p.simulate(a)
        with self.assertRaises(PermissionDenied):
            p.signed(a.pk, data, None)
        with self.assertRaises(ValidationError):
            p.signed(a.pk, *p.simulate(a, recipient="RENTER"))
        p.signed(a.pk, *p.simulate(a, False))
        a = p.sign(self.host, doc.pk)
        for _ in range(10):
            p.signed(a.pk, *p.simulate(a))
        self.assertEqual(SignatureEvent.objects.filter(status="SUCCEEDED").count(), 1)
        with self.assertRaises(ValidationError):
            p.collect(self.renter, i.pk)
        a = p.sign(self.renter, doc.pk)
        p.signed(a.pk, *p.simulate(a))
        a = p.collect(self.renter, i.pk)
        self.assertEqual(a, p.collect(self.renter, i.pk))
        p.paid(a.pk, *p.simulate(a, amount=1))
        self.assertEqual(a, p.collect(self.renter, i.pk))
        with self.assertRaises(PermissionDenied):
            p.reconcile(self.other, a.pk)
        p.reconcile(self.finance, a.pk)
        b.refresh_from_db()
        self.assertEqual(b.status, "ACCEPTED")
        f.cancel(self.host, b.pk, "Hủy")
        advance()
        self.assertEqual(
            FinancialObligation.objects.get(kind="REFUND", status="SETTLED").amount, i.amount
        )

    def test_it07_cancel_pending(self):
        b = self.accepted()
        self.signed(b)
        i = PaymentScheduleItem.objects.get(kind="DEPOSIT")
        a = p.collect(self.renter, i.pk)
        with self.assertRaises(ValidationError):
            p.paid(a.pk, *p.simulate(a, key="invalid"))
        self.assertEqual(a, p.collect(self.renter, i.pk))
        f.cancel(self.renter, b.pk, "Hủy")
        for _ in range(10):
            p.paid(a.pk, *p.simulate(a))
        advance()
        self.assertEqual(
            FinancialObligation.objects.get(kind="REFUND", status="SETTLED").amount, i.amount
        )
        self.assertEqual(Booking.objects.get().status, "CANCELLED")

    def test_it08_reopen(self):
        b = self.confirmed(delay=1)
        t = c.now()
        for kind in ("CHECK_IN", "CHECK_OUT"):
            with self.assertRaises(ValidationError):
                h.propose(self.renter, b.pk, kind, t, t + timedelta(minutes=10))
        t += timedelta(days=1)
        with patch("market.core.now", return_value=t):
            sid = h.propose(self.renter, b.pk, "CHECK_IN", t, t + timedelta(minutes=30)).pk
            token = h.issue(self.host, sid)
            h.open_session(self.staff, sid, token, "PC")
            h.present(self.renter, sid)
            r = h.record(
                self.staff,
                sid,
                {CargoDeclarationLine.objects.get().pk: (1, 3)},
                [image(i) for i in range(3)],
                dict(packaging="Móp"),
            )
            h.confirm(self.host, r.pk, "REJECT", self.password, "Móp")
            h.reject(self.host, sid, "Từ chối")
            advance()
            self.assertEqual(Booking.objects.get().status, "CONFIRMED")
            self.assertFalse(CommissionRecord.objects.exists())
            d = DisputeCase.objects.get()
            cases.assign(self.support, d.pk, "Tiếp nhận")
            result = cases.mediate(self.support, d.pk, 0, "Đồng ý bàn giao lại")
            cases.consent(self.host, result.pk)
            cases.consent(self.renter, result.pk)
            self.transfer(b)
            self.assertEqual(HandoverSession.objects.get().pk, sid)
            self.assertEqual(HandoverRevision.objects.count(), 2)

    def test_termination(self):
        b = self.confirmed(days=35)
        self.transfer(b)
        with self.assertRaises(ValidationError):
            f.cancel(self.renter, b.pk, "Hủy")
        x = changes.propose(self.host, b.pk, "Chấm dứt")
        with self.assertRaises(ValidationError):
            changes.resolve(self.support, x.pk)
        changes.consent(self.renter, x.pk)
        changes.resolve(self.support, x.pk)
        advance()
        self.assertEqual(Booking.objects.get().status, "TERMINATED")
        self.assertEqual(m.occupancy(self.listing, c.today(), b.end_date)[0], 40)
        self.assertFalse(FinancialObligation.objects.filter(kind="REFUND").exists())
        self.transfer(b, "CHECK_OUT")
        advance()
        self.assertEqual(Booking.objects.get().status, "CHECKED_OUT")

    def test_late_period(self):
        b = self.confirmed(days=35)
        self.transfer(b)
        with patch("market.core.now", return_value=c.now() + timedelta(days=34)):
            advance()
        self.assertEqual(Booking.objects.get().status, "IN_STORAGE")
        self.assertEqual(PaymentScheduleItem.objects.get(sequence_no=2).status, "OVERDUE")
        self.assertTrue(Notification.objects.filter(recipient=self.support, body="LATE").exists())

    def test_it12_external(self):
        b = self.confirmed()
        self.transfer(b)
        i = cases.incident(self.host, b.pk, "Móp", image(1))
        d = cases.dispute(self.host, b.pk, "Yêu cầu", 123, image(2), source=i)
        cases.assign(self.support, d.pk, "Có căn cứ")
        op = HoldOperation.objects.get()
        with self.assertRaises(PermissionDenied):
            cases.received(op.pk, p.simulate(op)[0], "bad")
        for _ in range(10):
            cases.received(op.pk, *p.simulate(op))
        cases.close(self.support, i.pk, "Liên kết")
        cases.message(self.renter, d.pk, "Kiểm tra", image(3))
        self.assertEqual(DisputeEvidence.objects.count(), 2)
        self.assertEqual(DisputeHold.objects.get().status, "HELD")
        with self.assertRaises(ValidationError):
            cases.mediate(self.support, d.pk, 124, "Cao")
        cases.mediate(self.support, d.pk, 10, "Đề xuất")
        cases.escalate(self.support, d.pk, "Không thống nhất")
        with patch("market.core.now", return_value=c.now() + timedelta(days=1)):
            self.transfer(b, "CHECK_OUT")
        with patch("market.core.now", return_value=b.claim_deadline):
            advance()
            self.assertEqual(Booking.objects.get().status, "CHECKED_OUT")
            cases.external(self.support, d.pk, 12, "Đã kiểm chứng", image(5))
            release = HoldOperation.objects.get(kind="RELEASE")
            cases.received(release.pk, *p.simulate(release, False))
            advance()
            self.assertEqual(DisputeHold.objects.get().status, "RELEASING")
            self.assertEqual(Booking.objects.get().status, "CHECKED_OUT")

            cases.retry(self.finance, release.pk)
            with self.assertRaises(ValidationError):
                cases.retry(self.finance, release.pk)
            advance(4)
            self.assertEqual(Booking.objects.get().status, "COMPLETED")

    def test_withdrawal(self):
        b = self.confirmed()
        self.transfer(b)
        d = cases.dispute(self.host, b.pk, "Móp", 100, image(2))
        cases.assign(self.support, d.pk, "Có căn cứ")
        advance()
        with self.assertRaises(PermissionDenied):
            cases.withdraw(self.renter, d.pk, "Rút")
        cases.withdraw(self.host, d.pk, "Rút")
        self.assertNotEqual(DisputeCase.objects.get().status, "CLOSED")
        advance()
        self.assertEqual(DisputeCase.objects.get().status, "CLOSED")
        self.assertFalse(FinancialObligation.objects.filter(kind="REFUND").exists())

    def test_payout(self):
        self.listing.daily_rate = 200000
        self.listing.save()
        b = self.confirmed(area=100)
        self.transfer(b)
        item = PaymentScheduleItem.objects.get(kind="RENT")
        d = cases.dispute(self.host, b.pk, "Test", 0, item=item)
        advance()
        self.assertFalse(CommissionRecord.objects.exists())
        cases.withdraw(self.host, d.pk, "Rút")
        settlement.evaluate(b.pk)
        self.assertEqual(support.report(self.finance)["income"], 0)
        op = FinancialObligation.objects.get(kind="PAYOUT_HOST")
        self.assertEqual(op.amount, 18000000)
        with transaction.atomic():
            a = p.start(op)
        p.paid(a.pk, *p.simulate(a, False))
        self.assertEqual(FinancialObligation.objects.get(pk=op.pk).status, "OPEN")
        a = settlement.retry(self.finance, op.pk)
        for _ in range(10):
            p.paid(a.pk, *p.simulate(a))
        advance()
        self.assertEqual(support.report(self.finance)["income"], 2000000)
        self.assertEqual(PaymentTransaction.objects.filter(obligation=op, status="SUCCEEDED").count(), 1)
        for amount in [1, 4]:
            with transaction.atomic():
                c.locked(b.pk)
                f.refund(item, amount, str(amount))
            advance()
        rev = CommissionRevision.objects.last()
        self.assertEqual((rev.net_rent, rev.fee, rev.host_net), (19999995, 2000000, 17999995))

    def test_files(self):
        for raw, mime in [
            (b"bad", "image/jpeg"),
            (b"bad", "application/pdf"),
            (b"%PDF-" + b"x" * 10_000_000, "application/pdf"),
        ]:
            with self.assertRaises(ValidationError):
                files.upload(SimpleUploadedFile("../../bad.jpg", raw, mime), self.other)
        f = image(8)
        f.name = "../bad.png"
        asset = files.upload(f, self.renter)
        self.assertRegex(asset.storage_key, r"^[0-9a-f]{32}$")
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(f"/files/{asset.pk}/").status_code, 403)

    def test_versions(self):
        b = self.accepted()
        pv = b.parameter_version
        fields = ["price_weight", "distance_weight", "fit_weight", "service_weight", "reputation_weight"]
        weights = {
            r.code: {k: getattr(r, k) for k in fields}
            for r in RankingProfile.objects.filter(parameter_version=pv)
        }
        data = {
            field.name: getattr(pv, field.name)
            for field in pv._meta.fields
            if field.name not in ["id", "version_no", "created_by", "published_at", "effective_at"]
        }
        with self.assertRaises(ValidationError):
            support.parameters(self.admin, dict(data, commission_pct=101), weights)
        with self.assertRaises(ValidationError):
            support.parameters(
                self.admin, data, dict(weights, PRICE=dict(weights["PRICE"], price_weight=90))
            )
        support.parameters(self.admin, dict(data, commission_pct=12), weights)
        b2 = self.accepted(delay=3)
        self.assertEqual(
            (b.parameter_version.commission_pct, b2.parameter_version.commission_pct), (10, 12)
        )
        v = c.current(CompatibilityVersion)
        pairs = {
            (r.group_a_id, r.group_b_id): r.compatible
            for r in CompatibilityRule.objects.filter(version=v)
        }
        support.matrix(self.admin, pairs)
        self.assertEqual(
            MatchCheckResult.objects.get(booking=b, stage="REQUEST").compatibility_version, v
        )
        rules = CompatibilityRule.objects.filter(
            version=c.current(CompatibilityVersion), group_a__code="G1", group_b__code="G1"
        )
        rules.delete()
        rows, errors = m.search(self.renter, self.org, demand(delay=6))
        self.assertEqual(rows, [])
        self.assertIn("X-COMPAT", errors)

    def test_equal_ranking(self):
        w = self.listing.warehouse
        self.listing.pk = None
        self.listing.zone_code = "B"
        self.listing.save()
        ListingCargoPolicy.objects.create(
            listing=self.listing, cargo_group=CargoGroup.objects.get(code="G1"), policy="ACCEPT"
        )
        rows, _ = m.search(
            self.renter, self.org, dict(demand(), lat=str(w.latitude), lon=str(w.longitude), radius=1)
        )
        self.assertEqual(len(rows), 2)
        self.assertLess(rows[0]["listing"].pk, rows[1]["listing"].pk)
        for r in rows:
            self.assertEqual((r["scores"]["price"], r["scores"]["distance"]), (1, 1))

    def test_reviews(self):
        # Three distinct business journeys, no artificial changes to historical scores.
        for day in range(3):
            with patch("market.core.now", return_value=c.now() + timedelta(days=day * 4)):
                b = self.confirmed()
                self.transfer(b)
                with patch("market.core.now", return_value=c.now() + timedelta(days=1)):
                    self.transfer(b, "CHECK_OUT")
                with patch("market.core.now", return_value=b.claim_deadline):
                    advance()
                    support.review(self.renter, b.pk, 4, "Tốt")
                    with self.assertRaises(ValidationError):
                        support.review(self.renter, b.pk, 1, "Lặp")
                    self.assertEqual(
                        m.reputation(self.host_org, "HOST", 3),
                        Decimal(".5") if day < 2 else Decimal(".8"),
                    )
        b = f.request(self.renter, self.org, self.listing.pk, demand(delay=23))
        support.hide(self.admin, Review.objects.first().pk, "Kiểm duyệt")
        self.assertEqual(m.reputation(self.host_org, "HOST", 3), Decimal(".5"))
        self.assertEqual(
            Decimal(MatchCheckResult.objects.get(booking=b).filter_results["host_reputation"]),
            Decimal(".8"),
        )
        self.assertEqual(support.report(self.admin, dict(state="COMPLETED"))["response_rate"], 100)

    def test_overdue_conflict(self):
        b = self.confirmed()
        self.transfer(b)
        future = self.confirmed(delay=1)
        with patch("market.core.now", return_value=c.now() + timedelta(days=1)):
            jobs.tick()
            self.assertEqual(support.conflicts(b), [(future.pk, 20)])
            with self.assertRaises(PermissionDenied):
                support.follow_up(self.renter, b.pk, "Sai quyền")
            support.follow_up(self.support, b.pk, "Liên hệ hai bên")
            self.client.force_login(self.support)
            screen = self.client.get("/workspace/?tab=cases")
            self.assertContains(screen, "Xung đột với booking")
            self.assertContains(screen, "Liên hệ hai bên")
            self.assertEqual(Booking.objects.get(pk=b.pk).status, "IN_STORAGE")
            self.assertEqual(Booking.objects.get(pk=future.pk).status, "CONFIRMED")
            self.assertTrue(
                Notification.objects.filter(recipient=self.support, body="RETURN_CONFLICT").exists()
            )

    def test_dispute_reminder(self):
        b = self.confirmed()
        self.transfer(b)
        d = cases.dispute(self.host, b.pk, "Móp", 10, image(1))
        cases.assign(self.support, d.pk, "Đã tiếp nhận")
        d.refresh_from_db()
        with patch("market.core.now", return_value=d.response_deadline):
            advance(2)
        self.assertEqual(DisputeCase.objects.get().status, "AWAITING_RESPONSE")
        self.assertEqual(DisputeHold.objects.get().status, "HELD")
        self.assertEqual(
            Notification.objects.filter(recipient=self.renter, body="RESPONSE_OVERDUE").count(), 1
        )
        self.client.force_login(self.host)
        self.assertContains(self.client.get(f"/booking/{b.pk}/"), "SIM-")
