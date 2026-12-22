"""NFR-001/002. Run explicitly with python scripts/manage.py test tests.benchmark."""

from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from http.client import HTTPConnection
from urllib.parse import urlencode, urlsplit
from django.test.testcases import LiveServerTestCase, LiveServerThread, ThreadedWSGIServer
import secrets, tempfile, threading, time
from django.db import connections
from django.test import TransactionTestCase, Client, override_settings
from identity.models import User
from market.management.commands.seed_demo import seed, grant
from market import core as c
from market.models import *
from .test_ui import search_form


class HttpServer(ThreadedWSGIServer):
    request_queue_size = 64


class HttpThread(LiveServerThread):
    server_class = HttpServer


class Load(LiveServerTestCase):
    server_thread_class = HttpThread
    host = "127.0.0.1"

    def test_load(self):
        with tempfile.TemporaryDirectory() as temp, override_settings(MEDIA_ROOT=temp):
            seed(secrets.token_urlsafe(24))
        clients = []
        org = Organization.objects.get(enterprise_code="DEMO-RENTER")
        role = Role.objects.get(code="REP")
        for i in range(20):
            user = User.objects.create_user(email=f"bench-{i}@demo.invalid", full_name=f"Demo {i}")
            grant(user, role, org)
            client = Client()
            client.force_login(user)
            client.get("/search/")
            clients.append(
                dict(
                    Cookie="; ".join(k + "=" + v.value for k, v in client.cookies.items()),
                    **{
                        "X-CSRFToken": client.cookies["csrftoken"].value,
                        "Content-Type": "application/x-www-form-urlencoded",
                    },
                )
            )
        w = SpaceListing.objects.first().warehouse
        start = c.today()
        end = start + timedelta(days=1)
        items = SpaceListing.objects.bulk_create(
            [
                SpaceListing(
                    warehouse=w,
                    zone_code=f"LOAD-{i}",
                    zone_description="NFR-001",
                    capacity_m2=100,
                    available_from=start,
                    available_to=end,
                    min_days=1,
                    max_days=5,
                    daily_rate=5000,
                    status="ACTIVE",
                )
                for i in range(497)
            ]
        )
        group = CargoGroup.objects.get(code="G1")
        ListingCargoPolicy.objects.bulk_create(
            [ListingCargoPolicy(listing=l, cargo_group=group, policy="ACCEPT") for l in items]
        )
        now = c.now()
        deadline = now + timedelta(hours=24)
        reservation_items = list(SpaceListing.objects.order_by("pk"))
        pv = c.current(ParameterVersion)
        books = Booking.objects.bulk_create(
            [
                Booking(
                    listing=l,
                    renter_org=org,
                    requested_by=user,
                    start_date=start,
                    end_date=end,
                    original_end_date=end,
                    area_m2=5,
                    accepted_daily_rate=l.daily_rate,
                    accepted_deposit=5 * l.daily_rate,
                    status="ACCEPTED",
                    response_deadline=deadline,
                    accepted_at=now,
                    hold_deadline=deadline,
                    parameter_version=pv,
                )
                for l in reservation_items
                for i in range(4)
            ]
        )
        CapacityReservation.objects.bulk_create(
            [
                CapacityReservation(
                    booking=b, start_date=start, end_date=end, status="HELD", hold_until=deadline
                )
                for b in books
            ]
        )
        CargoDeclarationLine.objects.bulk_create(
            [
                CargoDeclarationLine(
                    booking=b,
                    cargo_group=group,
                    line_no=1,
                    description="NFR-001",
                    packaging="Demo",
                    quantity=1,
                    unit="box",
                    weight_kg=1,
                    declared_value=1,
                    excluded_confirmed=True,
                )
                for b in books
            ]
        )
        self.assertEqual(
            (SpaceListing.objects.count(), CapacityReservation.objects.count()), (500, 2000)
        )
        barrier = threading.Barrier(20)

        def run(headers):
            addr = urlsplit(self.live_server_url)
            conn = HTTPConnection(addr.hostname, addr.port, timeout=25)
            readings = [[], []]
            try:
                for i in range(6):
                    for j in range(2):
                        barrier.wait(30)
                        t = time.perf_counter()
                        if j == 0:
                            conn.request("POST", "/search/", urlencode(search_form()), headers)
                        elif i % 2:
                            conn.request("POST", "/workspace/action/", "cmd=read", headers)
                        else:
                            conn.request("GET", "/workspace/?tab=notices", headers=headers)
                        result = conn.getresponse()
                        body = result.read()
                        dt = time.perf_counter() - t
                        if i:
                            readings[j].append(dt)
                        self.assertEqual(result.status, 302 if j and i % 2 else 200)
                        if not j:
                            self.assertIn("498 kho phù hợp".encode(), body)
                            self.assertIn(b"X-GEO", body)
                return readings
            except Exception:
                barrier.abort()
                raise
            finally:
                conn.close()
                connections.close_all()

        with ThreadPoolExecutor(20) as pool:
            stats = list(pool.map(run, clients))
        for idx, goal in enumerate([2, 1.5]):
            values = [v for s in stats for v in s[idx]]
            value = sorted(values)[94]
            self.assertEqual(len(values), 100)
            print(
                f"NFR-00{idx + 1} Django LiveServer HTTP, 20 users x 5, p95 {value:.3f}s, max {max(values):.3f}s, {'PASS' if value <= goal else 'FAIL'}"
            )
            with self.subTest(nfr=idx + 1):
                self.assertLessEqual(value, goal)

    def test_upload(self):
        import struct, zlib
        from io import BytesIO
        from PIL import Image
        from django.core.files.uploadedfile import SimpleUploadedFile
        from django.test.client import encode_multipart, BOUNDARY, MULTIPART_CONTENT

        with tempfile.TemporaryDirectory() as tmp, override_settings(MEDIA_ROOT=tmp):
            seed(secrets.token_urlsafe(24))
            client = Client()
            client.force_login(User.objects.get(email="host@demo.invalid"))
            client.get("/warehouse/new/")
            headers = dict(
                Cookie="; ".join(k + "=" + v.value for k, v in client.cookies.items()),
                **{"X-CSRFToken": client.cookies["csrftoken"].value, "Content-Type": MULTIPART_CONTENT},
            )
            addr = urlsplit(self.live_server_url)
            conn = HTTPConnection(addr.hostname, addr.port, timeout=25)
            readings = []
            try:
                for i in range(21):
                    buf = BytesIO()
                    Image.new("RGB", (1600, 1040), (i, 20, 30)).save(buf, format="PNG", compress_level=0)
                    png = buf.getvalue()
                    # Add a valid, ignorable ancillary chunk to hit the exact byte boundary.
                    n = 5_000_000 + (i == 20) - len(png) - 12
                    chunk = b"teSt" + bytes(n)
                    png = (
                        png[:-12]
                        + struct.pack(">I", n)
                        + chunk
                        + struct.pack(">I", zlib.crc32(chunk))
                        + png[-12:]
                    )
                    self.assertEqual(len(png), 5_000_000 + (i == 20))
                    data = dict(
                        name=f"TEST-{i}",
                        address="Demo",
                        region_code="Demo",
                        latitude=10,
                        longitude=100,
                        until=str(c.today() + timedelta(days=20)),
                        file=SimpleUploadedFile("demo.png", png, "image/png"),
                    )
                    body = encode_multipart(BOUNDARY, data)
                    t = time.perf_counter()
                    conn.request("POST", "/warehouse/new/", body, headers)
                    result = conn.getresponse()
                    result.read()
                    dt = time.perf_counter() - t
                    self.assertEqual(result.status, 302)
                    if i < 20:
                        self.assertRegex(result.getheader("Location"), r"/warehouse/\d+/new/")
                        readings.append(dt)
                    else:
                        self.assertEqual(result.getheader("Location"), "/warehouse/new/")
            finally:
                conn.close()
            self.assertEqual(WarehouseDocument.objects.filter(status="PENDING_REVIEW").count(), 20)
            p95 = sorted(readings)[18]
            print(f"NFR-003 loopback HTTP, 20 x 5 MB PNG, p95 {p95:.3f}s, 5,000,001 bytes rejected")
            self.assertLessEqual(p95, 5)
