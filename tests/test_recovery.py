"""IT-14, NFR-004/007. Separate real processes, disposable PostgreSQL database."""

import os, sys, secrets, subprocess, time, tempfile
from datetime import timedelta
from unittest.mock import patch
from django.test import override_settings, TransactionTestCase
from django.db import connection
from django.conf import settings
from identity.models import User
from market import booking, core as c, provider
from market.models import *
from market.management.commands.seed_demo import seed
from .test_booking import demand


class Restart(TransactionTestCase):
    def test_it14_process_restart(self):
        db = connection.settings_dict["NAME"]
        self.assertTrue(db.startswith("test_"))
        with tempfile.TemporaryDirectory() as tmp, override_settings(MEDIA_ROOT=tmp):
            seed(secrets.token_urlsafe(18))
            env = dict(os.environ, DB_NAME=db, PRIVATE_MEDIA_ROOT=tmp)

            def process(*args):
                return subprocess.run(
                    [sys.executable, "manage.py", *args],
                    env=env,
                    cwd=settings.BASE_DIR,
                    timeout=55,
                    capture_output=True,
                ).returncode

            renter = User.objects.get(email="renter@demo.invalid")
            host = User.objects.get(email="host@demo.invalid")
            org = Organization.objects.get(enterprise_code="DEMO-RENTER")
            lid = SpaceListing.objects.first().pk
            b = booking.request(renter, org, lid, demand(delay=6))
            booking.respond(host, b.pk, "ACCEPTED")
            doc = AgreementDocument.objects.get()
            booking.draft(doc.pk)
            for user in (host, renter):
                a = provider.sign(user, doc.pk)
                provider.signed(a.pk, *provider.simulate(a))
            for i in PaymentScheduleItem.objects.all():
                a = provider.collect(renter, i.pk)
                provider.paid(a.pk, *provider.simulate(a))
            booking.cancel(renter, b.pk, "Test")
            # Abrupt exit between a committed outgoing attempt and the dispatch of its callback.
            code = """import os
from market import provider
from market.models import FinancialObligation
from django.db import transaction
with transaction.atomic():
    provider.start(FinancialObligation.objects.filter(kind='REFUND').first())
os._exit(17)
"""
            self.assertEqual(process("shell", "-c", code), 17)
            attempt = PaymentTransaction.objects.get(status="PENDING")
            self.assertIsNone(attempt.resolved_at)
            self.assertTrue(BusinessEvent.objects.filter(processed_at=None).exists())
            for _ in range(20):
                booking.request(renter, org, lid, demand(delay=6))
            deadline = c.now() + timedelta(seconds=1)
            # Compress 48h for this disposable database only.
            self.assertEqual(
                Booking.objects.filter(status="REQUESTED").update(response_deadline=deadline), 20
            )
            time.sleep(max(0, (deadline - c.now()).total_seconds()))
            self.assertEqual(process("worker", "--once"), 0)
            gap = (c.now() - deadline).total_seconds()
            print(f"IT-14 / NFR-004 20 deadlines + restart + outbox {gap:.3f}s")
            self.assertLess(gap, 60)
            self.assertEqual(Booking.objects.filter(status="EXPIRED").count(), 20)
            self.assertTrue(Notification.objects.filter(recipient=host).exists())
            self.assertFalse(BusinessEvent.objects.filter(processed_at=None).exists())
            self.assertEqual(process("worker", "--once"), 0)
            self.assertEqual(
                PaymentTransaction.objects.filter(
                    obligation=attempt.obligation, status="SUCCEEDED"
                ).count(),
                1,
            )
            self.assertEqual(
                PaymentTransaction.objects.filter(obligation__kind="REFUND", status="SUCCEEDED").count(),
                2,
            )
