from datetime import timedelta
from unittest.mock import patch
from django.core.exceptions import ValidationError
from .test_booking import Journey
from market import booking as f, core as c, changes, provider as p, support, jobs, files
from market.models import *


class SupportTests(Journey):
    def test_it14(self):
        b = self.accepted()
        self.assertTrue(BusinessEvent.objects.filter(processed_at=None).exists())
        jobs.tick()
        jobs.tick()
        booking_notices = Notification.objects.filter(
            event__object_type="booking", event__object_id=b.pk
        )
        self.assertTrue(booking_notices.filter(recipient=self.host).exists())
        self.assertFalse(booking_notices.filter(recipient=self.other).exists())
        self.assertFalse(
            Notification.objects.filter(recipient=self.other)
            .exclude(
                event__object_type="organization",
                event__object_id=Organization.objects.get(enterprise_code="DEMO-OTHER").pk,
            )
            .exists()
        )
        self.signed(b)
        a = p.collect(self.renter, PaymentScheduleItem.objects.get(kind="DEPOSIT").pk)
        jobs.tick()
        jobs.tick()
        a.refresh_from_db()
        self.assertEqual(a.status, "SUCCEEDED")
        self.assertEqual(PaymentTransaction.objects.count(), 1)

    def test_it15(self):
        b = self.confirmed(days=3)
        self.accepted(days=2, delay=4)
        a = changes.extend(self.renter, b.pk, b.end_date + timedelta(days=3))
        self.assertEqual(changes.respond(self.host, a.pk, True).status, "REJECTED")
        a = changes.extend(self.renter, b.pk, b.end_date + timedelta(days=1))
        a = changes.respond(self.host, a.pk, True)
        self.assertEqual(a.status, "AWAITING_SIGNATURES")
        with patch("market.core.now", return_value=a.hold_deadline):
            jobs.tick()
        b.refresh_from_db()
        a.refresh_from_db()
        self.assertEqual(a.status, "EXPIRED")
        self.assertEqual(b.end_date, b.original_end_date)
        a = changes.extend(self.renter, b.pk, b.end_date + timedelta(days=1))
        a = changes.respond(self.host, a.pk, True)
        d = AgreementDocument.objects.get(amendment=a)
        f.draft(d.pk)
        for u in (self.renter, self.host):
            op = p.sign(u, d.pk)
            p.signed(op.pk, *p.simulate(op))
        b.refresh_from_db()
        self.assertEqual(b.end_date, b.original_end_date + timedelta(days=1))
        self.assertEqual(PaymentScheduleItem.objects.get(amendment=a).amount, 300000)

    def test_it16(self):
        b = self.confirmed()
        self.assertEqual(
            StatusChangeLog.objects.filter(event__object_type="booking", event__object_id=b.pk).count(),
            3,
        )
        with self.assertRaises(ValidationError):
            support.review(self.renter, b.pk, 4, "Demo")
        asset = AgreementDocument.objects.get().signed_file
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(f"/files/{asset.pk}/").status_code, 403)
        with open(files.default_storage.path(asset.storage_key), "ab") as file:
            file.write(b"x")
        with self.assertRaises(ValidationError):
            files.read(asset)

    def test_config(self):
        with self.assertRaises(ValidationError):
            support.template(self.admin, "No fields")
        with self.assertRaises(ValidationError):
            support.matrix(self.admin, {})
        self.assertEqual(support.report(self.finance)["income"], 0)

    def test_staff_gateway(self):
        support.staff(self.host, self.host_org, self.staff.email, False)
        self.assertFalse(c.capable(self.staff, "handover", self.host_org))
        support.staff(self.host, self.host_org, self.staff.email, True)
        self.assertTrue(c.capable(self.staff, "handover", self.host_org))
        self.accepted()
        gateway = support.mock_gateway
        with patch("market.support.mock_gateway", side_effect=lambda key, ch: gateway(key, ch, False)):
            support.notify()
        self.assertTrue(DeliveryAttempt.objects.filter(status="FAILED").exists())
        support.notify()
        self.assertTrue(DeliveryAttempt.objects.filter(attempt_no=2, status="SUCCEEDED").exists())

    def test_gateway_receipts(self):
        self.accepted()
        gateway = support.mock_gateway
        for response in (
            lambda k, ch: None,
            lambda k, ch: gateway("wrong", ch),
            lambda k, ch: (gateway(k, ch)[0], "invalid"),
        ):
            with patch("market.support.mock_gateway", side_effect=response):
                support.notify()
            self.assertFalse(DeliveryAttempt.objects.exclude(status="PENDING").exists())
        count = DeliveryAttempt.objects.count()
        self.assertGreater(count, 0)
        support.notify()
        support.notify()
        self.assertEqual(DeliveryAttempt.objects.filter(status="SUCCEEDED").count(), count)
