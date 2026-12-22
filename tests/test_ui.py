"""Application HTTP tests with PostgreSQL, uploaded media, real form processing and worker ticks."""

from datetime import timedelta
from hashlib import sha256
from unittest.mock import patch
from django.utils import timezone
from django.test import Client
from django.urls import reverse
from market import core as c, jobs, files, provider
from market.models import *
from .test_booking import Journey, demand
from .test_settlement import image, advance


def search_form():
    data = demand()
    (line,) = data.pop("lines")
    data.update({"form-0-" + k: v for k, v in line.items()})
    return dict(data, **{"form-TOTAL_FORMS": 1, "form-INITIAL_FORMS": 0})


class BrowserJourney(Journey):
    def test_it01_registration(self):
        data = dict(
            email="acme@demo.invalid",
            full_name="Demo Representative",
            address="Test",
            enterprise_code="SIM-4",
            legal_name="Acme",
            roles=["HOST", "RENTER"],
            password1=self.password,
            password2=self.password,
        )
        self.assertEqual(self.client.post("/register/", dict(data, address="")).status_code, 200)
        self.assertRedirects(self.client.post("/register/", data), "/workspace/")
        self.assertRedirects(self.client.get("/search/"), "/workspace/")
        self.assertEqual(self.client.get("/warehouse/new/").status_code, 403)
        self.client.post("/logout/")
        self.assertEqual(
            self.client.post("/register/", dict(data, email="zz@demo.invalid")).status_code, 200
        )
        org = Organization.objects.get(enterprise_code="SIM-4")
        from market import catalog

        for decision in ("REJECTED", "VERIFIED"):
            self.client.force_login(c.Membership.objects.get(organization=org).user)
            self.client.post("/workspace/action/", dict(cmd="document", file=image(1)))
            org.refresh_from_db()
            self.assertFalse(c.approved(org, "HOST"))
            catalog.verify(self.admin, org, decision, "Kiểm tra")
        self.assertEqual(self.client.get("/search/").status_code, 200)
        self.assertEqual(self.client.get("/warehouse/new/").status_code, 200)

    def test_http_journey(self):
        self.client.force_login(self.renter)
        result = self.client.post("/search/", search_form())
        self.assertContains(result, "Kho Cát Lái")
        path = reverse("detail", args=(self.listing.pk, result.context["key"]))
        self.assertNotContains(self.client.get(path), self.host.email)
        post = self.client.post(path)
        b = Booking.objects.get()
        path = reverse("deal", args=(b.pk,))
        self.assertRedirects(post, path)
        self.assertNotContains(self.client.get(path), self.host.email)
        for user in (self.other, self.finance, self.admin, self.support):
            self.client.force_login(user)
            self.assertEqual(self.client.get(path).status_code, 403)
            self.assertEqual(self.client.post(path, {"cmd": "ACCEPTED"}).status_code, 403)

        def act(user, cmd, **fields):
            self.client.force_login(user)
            res = self.client.post(path, dict(cmd=cmd, **fields))
            self.assertRedirects(res, path)

        act(self.host, "ACCEPTED")
        advance(1)
        doc = AgreementDocument.objects.get()
        act(
            self.renter,
            "insurance",
            certificate_no="SIM-1",
            insured_value=1,
            valid_from=b.start_date,
            valid_to=b.end_date,
            attachment=image(8),
        )
        self.assertEqual(InsuranceReference.objects.get().contract, doc.contract)
        act(self.host, "sign", pk=doc.pk)
        act(self.renter, "sign", pk=doc.pk)
        advance(1)
        doc.refresh_from_db()
        asset = doc.signed_file
        self.assertEqual(
            sha256(b"".join(self.client.get(f"/files/{asset.pk}/").streaming_content)).hexdigest(),
            asset.sha256,
        )
        for item in PaymentScheduleItem.objects.all():
            act(self.renter, "collect", pk=item.pk)
        advance(1)
        self.assertContains(self.client.get(path), self.host.email)
        self.assertFalse(CommissionRecord.objects.exists())
        for day, kind in enumerate(("CHECK_IN", "CHECK_OUT")):
            now = c.now() + timedelta(days=day)
            local = timezone.localtime(now).replace(tzinfo=None)
            with patch("market.core.now", return_value=now):
                act(
                    self.renter,
                    "propose",
                    kind=kind,
                    start=local.isoformat(),
                    end=(local + timedelta(hours=1)).isoformat(),
                )
                sid = HandoverSession.objects.get(kind=kind).pk
                self.client.force_login(self.host)
                result = self.client.post(path, dict(cmd="issue", pk=sid))
                self.assertEqual(result["Cache-Control"], "no-store")
                act(self.host, "open", pk=sid, token=result.context["code"], device="Chrome")
                act(self.renter, "present", pk=sid)
                line = CargoDeclarationLine.objects.get()
                act(
                    self.staff,
                    "record",
                    pk=sid,
                    photos=[image(i) for i in range(3)],
                    packaging="Tốt",
                    returned=True,
                    **{f"qty{line.pk}": 1 + day, f"kg{line.pk}": 3},
                )
                r = HandoverRevision.objects.get(session_id=sid)
                act(self.host, "confirm", pk=r.pk, password=self.password, decision="ACCEPT")
                act(self.renter, "confirm", pk=r.pk, password=self.password, decision="ACCEPT")
                advance(2)
        self.assertContains(self.client.get(path), "Chênh lệch")
        self.assertEqual(HandoverLine.objects.get(revision__session__kind="CHECK_IN").quantity, 1)
        b.refresh_from_db()
        self.assertEqual(b.status, "CHECKED_OUT")
        self.assertEqual(b.claim_deadline - b.checked_out_at, timedelta(hours=48))
        with patch("market.core.now", return_value=b.claim_deadline):
            advance()
        b.refresh_from_db()
        self.assertEqual(b.status, "COMPLETED")
        act(self.renter, "review", score=5, note="Tốt")
        self.assertEqual(Review.objects.count(), 1)
        self.client.force_login(self.host)
        self.assertContains(self.client.get(path), "Phí ")
        self.client.force_login(self.other)
        photo = HandoverEvidence.objects.first().file
        self.assertEqual(self.client.get(f"/files/{photo.pk}/").status_code, 403)

    def test_sessions(self):
        self.assertEqual(Client(enforce_csrf_checks=True).post("/login/", {}).status_code, 403)
        for key, seconds in [("seen", 1800), ("first_seen", 43200)]:
            self.client.force_login(self.host)
            self.client.get("/workspace/")
            session = self.client.session
            session[key] = timezone.now().timestamp() - seconds
            session.save()
            self.assertEqual(self.client.get("/workspace/").status_code, 302)
        self.client.force_login(self.host)
        old = self.client.cookies["sessionid"].value
        self.client.post("/logout/")
        self.client.cookies["sessionid"] = old
        self.assertEqual(self.client.get("/workspace/").status_code, 302)
