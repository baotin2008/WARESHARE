"""Additional post-install checks on the isolated, in-memory demo only.

Requires both browser journeys in docs/operations.md to have reached Checked-out.
Run with Python on the host. Commands use the runtime role, private files and PostgreSQL.
"""

from pathlib import Path
import os, subprocess, sys


def probe():
    from django.db import connection, transaction
    from django.core.exceptions import ValidationError, PermissionDenied
    from django.test import Client
    from django.core.files.uploadedfile import SimpleUploadedFile
    from identity.models import User
    from market import booking, provider, cases, support, files
    from market.models import (
        Booking,
        Organization,
        Contract,
        SpaceListing,
        PaymentScheduleItem,
        HandoverSession,
        DisputeCase,
        StatusChangeLog,
        BusinessEvent,
        PaymentTransaction,
        HoldOperation,
        DisputeHold,
        AgreementDocument,
        FinancialObligation,
        SignatureEvent,
    )
    from tests.test_booking import demand
    from tests.test_settlement import image

    assert not sys.flags.optimize
    assert " /private_media tmpfs " in Path("/proc/mounts").read_text()
    r, h, s, a = [
        User.objects.get(email=key + "@demo.invalid") for key in ("renter", "host", "support", "admin")
    ]
    b = Booking.objects.filter(status="CHECKED_OUT").first()
    assert b and b.renter_org.contact_email == r.email
    with transaction.atomic():
        # Keep all commands in an outer transaction for the disposable QA fixture.
        d = cases.dispute(h, b.pk, "Kiểm tra", 100, image(7))
        cases.assign(s, d.pk, "Có ảnh")
        hold = HoldOperation.objects.get(hold__dispute=d)
        for _ in range(10):
            cases.received(hold.pk, *provider.simulate(hold))
        result = cases.mediate(s, d.pk, 40, "Phân bổ")
        cases.consent(h, result.pk)
        cases.consent(r, result.pk)
        release = HoldOperation.objects.get(hold__dispute=d, kind="RELEASE")
        for _ in range(10):
            cases.received(release.pk, *provider.simulate(release))
        ops = FinancialObligation.objects.filter(dispute_hold__dispute=d)
        assert ops.count() == 2
        assert booking.total(ops.filter(kind="REFUND")) == 60
        assert booking.total(ops.filter(kind="COMPENSATION")) == 40
        for attempt in PaymentTransaction.objects.filter(obligation__in=ops):
            for _ in range(10):
                provider.paid(attempt.pk, *provider.simulate(attempt))
        cases.dispatch()
        assert ops.filter(status="SETTLED").count() == 2
        assert PaymentTransaction.objects.filter(obligation__in=ops).count() == 2
        assert DisputeHold.objects.get(dispute=d).status == "RELEASED"
        print("PASS NFR-006 ten identical callbacks for hold, release, refund and compensation")
        b2 = booking.request(r, b.renter_org, b.listing_id, demand(delay=3))
        booking.respond(h, b2.pk, "ACCEPTED")
        doc = AgreementDocument.objects.get(contract__booking=b2)
        booking.draft(doc.pk)
        for u in (r, h):
            receipt = provider.sign(u, doc.pk)
            # No response received. Retrying must return the pending operation.
            assert provider.sign(u, doc.pk).request_key == receipt.request_key
            for _ in range(10):
                provider.signed(receipt.pk, *provider.simulate(receipt))
        assert SignatureEvent.objects.filter(document=doc, status="SUCCEEDED").count() == 2
        item = PaymentScheduleItem.objects.get(booking=b2, kind="DEPOSIT")
        pay = provider.collect(r, item.pk)
        assert provider.collect(r, item.pk).request_key == pay.request_key
        for _ in range(10):
            provider.paid(pay.pk, *provider.simulate(pay))
        assert PaymentTransaction.objects.filter(obligation=pay.obligation).count() == 1
        print("PASS signature and payment no-response retries share the original key")
        from datetime import timedelta
        from unittest.mock import patch
        from market import core as c, handover, matching
        from market.models import HandoverToken, OrganizationRole, CompatibilityVersion

        extra = provider.collect(r, PaymentScheduleItem.objects.get(booking=b2, kind="RENT").pk)
        provider.paid(extra.pk, *provider.simulate(extra))
        b3 = booking.request(r, b.renter_org, b.listing_id, demand(delay=3, area=20))
        booking.respond(h, b3.pk, "ACCEPTED")
        doc3 = AgreementDocument.objects.get(contract__booking=b3)
        booking.draft(doc3.pk)
        for u in (r, h):
            sig = provider.sign(u, doc3.pk)
            provider.signed(sig.pk, *provider.simulate(sig))
        for item3 in PaymentScheduleItem.objects.filter(booking=b3):
            tr = provider.collect(r, item3.pk)
            provider.paid(tr.pk, *provider.simulate(tr))
        moment = c.now() + timedelta(days=3)
        with patch("market.core.now", return_value=moment):
            sid1, sid2 = [
                handover.propose(r, obj.pk, "CHECK_IN", moment, moment + timedelta(hours=30)).pk
                for obj in (b2, b3)
            ]
            token = handover.issue(h, sid1)
            token2 = handover.issue(h, sid2)
            try:
                handover.open_session(h, sid2, token, "QA")
            except ValidationError:
                pass
            else:
                raise AssertionError("cross-booking QR")
            expiry = HandoverToken.objects.get(session_id=sid1).expires_at
            with patch("market.core.now", return_value=expiry):
                try:
                    handover.open_session(h, sid1, token, "QA")
                except ValidationError:
                    pass
                else:
                    raise AssertionError("expired QR")
            handover.open_session(h, sid2, token2, "QA")
        print("PASS FR-035 wrong session and exact expiry within an open time slot")
        host_org = b.listing.warehouse.organization
        OrganizationRole.objects.create(organization=host_org, role="RENTER", status="APPROVED")
        assert (
            "X-STATUS"
            in matching.check(b.listing, demand(), host_org, c.current(CompatibilityVersion))[0]
        )
        try:
            booking.request(h, host_org, b.listing_id, demand())
        except ValidationError:
            pass
        else:
            raise AssertionError("self-rental")
        print("PASS FR-012/019 self-rental denied for a dual-role organization")
        bad = '<script>alert("x")</script>'
        cases.incident(h, b.pk, bad)
        client = Client(HTTP_HOST="localhost")
        client.force_login(h)
        html = client.get(f"/booking/{b.pk}/")
        assert (
            html.status_code == 200
            and b"&lt;script&gt;" in html.content
            and bad.encode() not in html.content
        )
        try:
            files.upload(SimpleUploadedFile("bad.pdf", b"<html>bad</html>", "application/pdf"), h)
        except ValidationError:
            pass
        else:
            raise AssertionError("Invalid PDF")
        print("PASS NFR-013 escaped markup and rejected fake PDF")
        from market.models import HandoverEvidence, WarehouseDocument, DisputeEvidence

        signed = AgreementDocument.objects.get(contract__booking=b, amendment=None).signed_file_id
        photo = HandoverEvidence.objects.filter(revision__session__booking=b).first().file_id
        warehouse = WarehouseDocument.objects.filter(warehouse=b.listing.warehouse).first().file_id
        proof = DisputeEvidence.objects.get(dispute=d).file_id
        paths = {
            f"/booking/{b.pk}/": {"host", "renter", "staff"},
            f"/case/{d.pk}/": {"support", "host", "renter"},
            f"/files/{signed}/": {"host", "renter"},
            f"/files/{photo}/": {"support", "host", "renter", "staff"},
            f"/files/{proof}/": {"support", "host", "renter"},
            f"/files/{warehouse}/": {"host", "admin"},
        }
        for key in ("host", "renter", "staff", "other", "admin", "support", "finance"):
            client = Client(HTTP_HOST="localhost")
            client.force_login(User.objects.get(email=key + "@demo.invalid"))
            for path, allowed in paths.items():
                resp = client.get(path)
                assert resp.status_code == (200 if key in allowed else 403), (
                    key,
                    path,
                    resp.status_code,
                )
                if resp.streaming:
                    assert b"".join(resp.streaming_content)
            if key not in ("host", "renter"):
                assert client.post(f"/booking/{b2.pk}/", dict(cmd="sign", pk=doc.pk)).status_code == 403
            if key != "admin":
                assert (
                    client.post(
                        "/workspace/action/",
                        dict(cmd="verify", pk=b.renter_org.pk, decision="SUSPENDED", note="TEST"),
                    ).status_code
                    == 403
                )
            if key != "finance":
                assert (
                    client.post("/workspace/action/", dict(cmd="reconcile", pk=pay.pk)).status_code
                    == 403
                )
            if key != "support":
                assert client.post("/workspace/action/", dict(cmd="resolve", pk=1)).status_code == 403
        print("PASS NFR-010 seven identities, 42 object reads, 23 denied writes")
        client = Client(HTTP_HOST="localhost")
        client.force_login(a)
        screen = client.get(f"/workspace/?tab=logs&type=booking&oid={b.pk}")
        assert screen.status_code == 200 and f"booking #{b.pk}".encode() in screen.content
        for model in (
            Organization,
            SpaceListing,
            Booking,
            Contract,
            PaymentScheduleItem,
            HandoverSession,
            DisputeCase,
        ):
            kind = model._meta.db_table
            count = 0
            for obj in model.objects.all():
                old = None
                for log in (
                    StatusChangeLog.objects.filter(event__object_type=kind, event__object_id=obj.pk)
                    .select_related("event")
                    .order_by("pk")
                ):
                    assert log.old_status == old and log.new_status == log.event.payload["status"]
                    assert log.event.event_type == "STATUS" and log.event.occurred_at
                    old = log.new_status
                    count += 1
                assert obj.status == old, (kind, obj.pk)
            assert (
                count
                and count == BusinessEvent.objects.filter(object_type=kind, event_type="STATUS").count()
            )
            print(kind, count, "consistent status logs")
        with connection.cursor() as cur:
            cur.execute(
                "SELECT current_user,has_table_privilege(current_user,'status_change_log','UPDATE'),has_table_privilege(current_user,'status_change_log','DELETE')"
            )
            assert cur.fetchone() == ("wareshare_web", False, False)
        print("PASS FR-074 seven object types, admin filter, runtime has no UPDATE/DELETE on history")
        transaction.set_rollback(True)


if __name__ == "__main__":
    if os.getenv("COMPOSE_PROJECT_NAME") != "wareshare_offline_qa":
        raise SystemExit("Requires the isolated offline QA project.")
    subprocess.run(
        [
            "docker",
            "compose",
            "exec",
            "-T",
            "db",
            "sh",
            "-ec",
            "grep -q ' /var/lib/postgresql/data tmpfs ' /proc/mounts",
        ],
        check=True,
    )
    import inspect

    code = "import sys\nfrom pathlib import Path\n" + inspect.getsource(probe) + "\nprobe()\n"
    subprocess.run(
        [
            "docker",
            "compose",
            "exec",
            "-T",
            "web",
            "python",
            "manage.py",
            "shell",
            "--no-imports",
            "-c",
            code,
        ],
        check=True,
    )
