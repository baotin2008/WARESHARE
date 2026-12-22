import json, secrets, tempfile
from pathlib import Path
from django.db import connection, transaction, IntegrityError
from django.test import TestCase, override_settings
from identity.models import User
from market.management.commands.seed_demo import seed
from market.core import *


class Demo(TestCase):
    @classmethod
    def setUpClass(cls):
        root = tempfile.TemporaryDirectory()
        cls.addClassCleanup(root.cleanup)
        settings = override_settings(MEDIA_ROOT=root.name)
        settings.enable()
        cls.addClassCleanup(settings.disable)
        cls.password = secrets.token_urlsafe(14)
        super().setUpClass()

    @classmethod
    def setUpTestData(cls):
        seed(cls.password)
        for code in ("admin", "host", "renter", "other", "support", "finance", "staff"):
            setattr(cls, code, User.objects.get(email=code + "@demo.invalid"))
        cls.listing = SpaceListing.objects.first()
        cls.org = Organization.objects.get(enterprise_code="DEMO-RENTER")
        cls.host_org = cls.listing.warehouse.organization


class Foundation(Demo):
    def test_schema(self):
        spec = json.loads(Path(__file__).with_name("schema.json").read_text())
        with connection.cursor() as c:
            c.execute(
                """SELECT relname,attname,upper(format_type(atttypid,atttypmod)),NOT attnotnull FROM pg_attribute JOIN pg_class ON attrelid=oid WHERE attnum>0 AND NOT attisdropped AND relnamespace='public'::regnamespace AND relkind='r'"""
            )
            cols = {
                (t, k): (
                    typ.replace("CHARACTER VARYING", "VARCHAR").replace(
                        "TIMESTAMP WITH TIME ZONE", "TIMESTAMPTZ"
                    ),
                    nullable,
                )
                for t, k, typ, nullable in c.fetchall()
                if t in spec
            }
            c.execute(
                """SELECT conrelid::regclass::text,a.attname,confrelid::regclass::text FROM pg_constraint JOIN pg_attribute a ON a.attrelid=conrelid AND a.attnum=conkey[1] WHERE contype='f'"""
            )
            fks = {(t, k): fk for t, k, fk in c.fetchall() if t in spec}
        self.assertEqual(len(spec), 64)
        self.assertEqual(len(fks), 119)
        self.assertEqual(len(cols), sum(map(len, spec.values())))
        for t, fields in spec.items():
            for k, (typ, null, fk, unique) in fields.items():
                self.assertEqual(cols[t, k], (typ, null), f"{t}.{k}")
                self.assertEqual(fks.get((t, k)), fk)

    def test_constraints(self):
        for update in (dict(capacity_m2=-1), dict(temp_min=1), dict(status="BAD")):
            with self.assertRaises(IntegrityError), transaction.atomic():
                SpaceListing.objects.filter(pk=self.listing.pk).update(**update)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Membership.objects.create(organization=self.org, user=self.renter, status="ACTIVE")
        with self.assertRaises(IntegrityError), transaction.atomic():
            Membership.objects.create(organization_id=-1, user=self.renter, status="ACTIVE")
            connection.cursor().execute("SET CONSTRAINTS ALL IMMEDIATE")

    def test_access(self):
        self.assertTrue(self.renter.password.startswith("argon2$argon2id"))
        self.assertFalse(capable(self.staff, "sign", self.host_org))
        self.assertFalse(capable(self.renter, "trade", self.host_org))
        self.assertTrue(capable(self.staff, "handover", self.host_org))
        path = f"/files/{WarehouseDocument.objects.first().file_id}/"
        for key, status in (("renter", 403), ("host", 200), ("admin", 200)):
            self.assertEqual(
                self.client.post(
                    "/login/", {"username": key.upper() + "@DEMO.INVALID", "password": self.password}
                ).status_code,
                302,
            )
            self.assertEqual(self.client.get(path).status_code, status)
            self.client.post("/logout/")
            self.assertEqual(self.client.get(path).status_code, 302)
        for i in range(5):
            self.assertFalse(self.client.login(email=self.staff.email, password="incorrect"))
        self.assertFalse(self.client.login(email=self.staff.email, password=self.password))
