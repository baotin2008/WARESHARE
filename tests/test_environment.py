"""Technical checks using only Django's disposable PostgreSQL test database."""
import os
from unittest.mock import patch
from uuid import uuid4

import psycopg
from django.contrib.staticfiles import finders
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.db import OperationalError, connection, transaction
from django.template.loader import render_to_string
from django.test import SimpleTestCase, TransactionTestCase


class EnvironmentTests(SimpleTestCase):
    def test_bootstrap_is_local(self):
        html = render_to_string("base.html")
        for name in ("bootstrap.min.css", "bootstrap.bundle.min.js"):
            path = "vendor/bootstrap/" + name
            self.assertTrue(finders.find(path))
            self.assertIn("/static/" + path, html)

    def test_private_files(self):
        name = default_storage.save(uuid4().hex, ContentFile(b"storage probe"))
        self.addCleanup(default_storage.delete, name)
        with default_storage.open(name) as f:
            self.assertEqual(f.read(), b"storage probe")
        self.assertEqual(os.stat(default_storage.path(name)).st_mode & 0o777, 0o600)
        with self.assertRaises(NotImplementedError):
            default_storage.url(name)
        for prefix in ("/media/", "/private_media/", "/static/"):
            self.assertEqual(self.client.get(prefix + name).status_code, 404)

    def test_unavailable(self):
        with patch("config.urls.connection") as unavailable:
            unavailable.cursor.side_effect = OperationalError("probe")
            response = self.client.get("/health/")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "unavailable"})


class PostgreSQLTests(TransactionTestCase):
    def setUp(self):
        self.assertEqual(connection.vendor, "postgresql")
        with connection.cursor() as cur:
            cur.execute("SELECT current_database(), pg_backend_pid()")
            name, self.pid = cur.fetchone()
            self.assertEqual(name, "test_" + os.environ["DB_NAME"])
            self.assertEqual(connection.pg_version // 10000, 17)
            cur.execute("CREATE TABLE technical_probe (id integer PRIMARY KEY)")
        self.addCleanup(self.drop_probe)

    def drop_probe(self):
        with connection.cursor() as cur:
            cur.execute("DROP TABLE technical_probe")

    def second_connection(self):
        return psycopg.connect(**connection.get_connection_params(), autocommit=True)

    def test_health(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_commit_and_rollback(self):
        with self.second_connection() as observer, connection.cursor() as cur:
            query = "SELECT id FROM technical_probe ORDER BY id"
            with transaction.atomic():
                cur.execute("INSERT INTO technical_probe VALUES (1)")
                self.assertEqual(observer.execute(query).fetchall(), [])
            self.assertEqual(observer.execute(query).fetchall(), [(1,)])
            with transaction.atomic():
                cur.execute("INSERT INTO technical_probe VALUES (2)")
                cur.execute(query)
                self.assertEqual(cur.fetchall(), [(1,), (2,)])
                transaction.set_rollback(True)
            self.assertEqual(observer.execute(query).fetchall(), [(1,)])

    def test_row_lock(self):
        lock = "SELECT id FROM technical_probe WHERE id = %s FOR UPDATE NOWAIT"
        with self.second_connection() as other, connection.cursor() as cur:
            self.assertNotEqual(self.pid, other.info.backend_pid)
            cur.execute("INSERT INTO technical_probe VALUES (1), (2)")
            with transaction.atomic():
                cur.execute(lock, (1,))
                self.assertEqual(cur.fetchone(), (1,))
                self.assertEqual(other.execute(lock, (2,)).fetchone(), (2,))
                with self.assertRaises(psycopg.errors.LockNotAvailable) as caught:
                    other.execute(lock, (1,))
                self.assertEqual(caught.exception.sqlstate, "55P03")
            self.assertEqual(other.execute(lock, (1,)).fetchone(), (1,))
