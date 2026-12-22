from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from functools import wraps
from io import BytesIO
import base64, json
import qrcode
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError, ObjectDoesNotExist, PermissionDenied
from django.db import transaction, IntegrityError, DataError
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from django.views.decorators.http import require_POST
from . import (
    forms,
    core as c,
    matching,
    catalog,
    booking,
    provider,
    changes,
    handover as h,
    cases,
    settlement,
    support,
    files,
)
from .models import *


def error(request, e):
    if isinstance(e, ValidationError):
        msg = " · ".join(e.messages)
    elif isinstance(e, IntegrityError):
        msg = "Dữ liệu trùng hoặc vi phạm ràng buộc."
    else:
        msg = "Vui lòng kiểm tra lại mã, số liệu và trạng thái hiện tại."
    messages.error(request, "Không thể thực hiện. " + msg)


def handle(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        try:
            return view(request, *args, **kwargs)
        except (
            IntegrityError,
            ValidationError,
            ObjectDoesNotExist,
            ValueError,
            KeyError,
            InvalidOperation,
            DataError,
            OverflowError,
        ) as e:
            error(request, e)
            if request.method == "POST" and request.path.startswith(
                ("/booking/", "/case/", "/warehouse/", "/listing/")
            ):
                return redirect(request.path)
            return redirect("workspace")

    return login_required(wrapper)


def context(req):
    u = req.user
    memberships = (
        Membership.objects.filter(user=u, status="ACTIVE").select_related("organization").order_by("id")
    )
    mem = (
        next((m for m in memberships if m.organization_id == req.session.get("org")), None)
        or memberships.first()
    )
    o = mem.organization if mem else None
    org_roles = MembershipRole.objects.filter(membership=mem).values("role_id") if mem else []
    platform_roles = PlatformRole.objects.filter(user=u).values("role_id")
    granted = set(
        RolePermission.objects.filter(
            Q(role__scope="PLATFORM", role_id__in=platform_roles)
            | Q(role__scope="ORGANIZATION", role_id__in=org_roles)
        ).values_list("role__scope", "permission__code")
    )
    permissions = {
        k: ("ORGANIZATION", k) in granted for k in ["manage", "publish", "trade", "handover", "sign"]
    }
    permissions.update(
        {
            k: ("PLATFORM", k) in granted
            for k in ["verify", "finance", "support", "report", "config", "audit"]
        }
    )
    return dict(
        org=o,
        memberships=memberships,
        perms=permissions,
        platform=any(permissions[k] for k in ["verify", "finance", "support"]),
        can_host=bool(o and permissions["publish"] and c.approved(o, "HOST")),
        can_rent=bool(o and permissions["trade"] and c.approved(o, "RENTER")),
        unread=Notification.objects.filter(recipient=u, read_at=None).count(),
    )


def home(req):
    return render(
        req,
        "home.html",
        dict(
            groups=CargoGroup.objects.all(),
            regions=Warehouse.objects.filter(status="ACTIVE", organization__status="VERIFIED")
            .values_list("region_code", flat=True)
            .distinct(),
            today=c.today(),
        ),
    )


def register(req):
    form = forms.Registration(req.POST or None)
    if req.method == "POST" and form.is_valid():
        d = form.cleaned_data
        try:
            user = form.save(commit=False)
            catalog.register(
                user,
                dict(
                    enterprise_code=d["enterprise_code"],
                    legal_name=d["legal_name"],
                    representative_name=user.full_name,
                    address=d["address"],
                ),
                d["roles"],
            )
            login(req, user, backend="identity.auth.AccountBackend")
            return redirect("workspace")
        except IntegrityError:
            form.add_error(None, "Mã doanh nghiệp hoặc email đã tồn tại.")
    return render(req, "register.html", {"form": form})


@handle
def workspace(req):
    ctx = context(req)
    o = ctx["org"]
    u = req.user
    p = ctx["perms"]
    section = req.GET.get("tab", "home")
    if o:
        books = Booking.objects.filter(Q(renter_org=o) | Q(listing__warehouse__organization=o)).order_by(
            "-id"
        )
        ctx.update(
            books=books,
            warehouses=Warehouse.objects.filter(organization=o),
            listings=SpaceListing.objects.filter(warehouse__organization=o),
            roles=OrganizationRole.objects.filter(organization=o),
        )
    if p["verify"]:
        ctx.update(
            orgs=Organization.objects.all(),
            documents=OrganizationDocument.objects.all(),
            pending=SpaceListing.objects.all(),
            safety=WarehouseDocument.objects.all(),
            reviews=Review.objects.filter(status="ACTIVE"),
        )
    if p["config"]:
        ctx.update(
            params=ParameterVersion.objects.last(),
            profiles=RankingProfile.objects.filter(parameter_version=c.current(ParameterVersion)),
            rules=CompatibilityRule.objects.filter(version=c.current(CompatibilityVersion)),
            template=c.current(ContractTemplate),
        )
    if p["audit"]:
        logs = StatusChangeLog.objects.select_related("event").order_by("-id")
        if req.GET.get("type"):
            logs = logs.filter(event__object_type=req.GET["type"])
        if req.GET.get("oid"):
            logs = logs.filter(event__object_id=int(req.GET["oid"]))
        ctx["logs"] = logs[:150]
    if p["support"]:
        incidents = Incident.objects.all()
        for i in incidents:
            i.assets = IncidentEvidence.objects.filter(incident=i)
        ctx.update(
            disputes=DisputeCase.objects.all(),
            incidents=incidents,
            pending_changes=BookingChange.objects.filter(status="APPROVED"),
            overdue=Booking.objects.filter(
                status__in=["CONFIRMED", "IN_STORAGE", "TERMINATED"], end_date__lte=c.today()
            ),
        )
        for b in ctx["overdue"]:
            b.conflicts = support.conflicts(b)
            b.notes = BusinessEvent.objects.filter(
                object_type="booking", object_id=b.pk, event_type="RETURN_FOLLOWUP"
            ).order_by("pk")
    if p["finance"]:
        from django.db.models import Exists, OuterRef

        ctx.update(
            transfers=FinancialObligation.objects.annotate(
                failed=Exists(
                    PaymentTransaction.objects.filter(obligation_id=OuterRef("pk"), status="FAILED")
                )
            ).order_by("-id")[:150],
            hold_errors=HoldOperation.objects.filter(
                status="FAILED",
                pk__in=HoldOperation.objects.order_by("hold_id", "kind", "-pk")
                .distinct("hold_id", "kind")
                .values("pk"),
            ),
            unknown=PaymentTransaction.objects.filter(status="PENDING"),
            reconciliations=ReconciliationRecord.objects.order_by("-id")[:100],
        )
    if p["report"] and section == "home":
        ctx.update(
            report=support.report(u, req.GET),
            all_orgs=Organization.objects.order_by("legal_name"),
            states=Booking.objects.values_list("status", flat=True).distinct(),
        )
    ctx.update(tab=section, notices=Notification.objects.filter(recipient=u).order_by("-id")[:100])
    return render(req, "workspace.html", ctx)


@handle
def search(req):
    ctx = context(req)
    if not ctx["can_rent"]:
        messages.error(req, "Cần vai trò Renter đã xác minh để ghép kho.")
        return redirect("workspace")
    initial = dict(
        region=req.GET.get("region", ""),
        area=req.GET.get("area", ""),
        start=req.GET.get("start") or c.today(),
        end=req.GET.get("end") or c.today() + timedelta(days=30),
        profile="BALANCED",
    )
    f = forms.Search(req.POST or None, initial=initial)
    lines = forms.CargoSet(req.POST or None)
    if not req.POST:
        lines[0].initial["group"] = req.GET.get("group", "G1")
    from django.core.paginator import Paginator

    if req.method == "GET" and "page" in req.GET:
        saved = req.session.get("demand")
        c.require(
            saved and saved[0] == req.GET.get("key") and saved[1] == ctx["org"].pk,
            "Phiên tìm kiếm đã thay đổi.",
        )
        key, _, q = saved
        rows, errors = matching.search(req.user, ctx["org"], q)
        ctx.update(
            results=Paginator(rows, 10).get_page(req.GET["page"]),
            errors=errors,
            matched=True,
            key=key,
            q=q,
        )
        f = forms.Search(
            initial=dict(
                q,
                services=list(
                    ServiceCatalog.objects.filter(code__in=q["services"]).values_list("pk", flat=True)
                ),
            )
        )
        lines = forms.CargoSet(initial=q["lines"])
    if req.method == "POST" and f.is_valid() and lines.is_valid():
        d = f.cleaned_data
        d["certs"] = [v.strip().upper() for v in d["certs"].split(",") if v.strip()]
        d["services"] = [s.code for s in d["services"]]
        q = json.loads(json.dumps(dict(d, lines=[r for r in lines.cleaned_data if r]), default=str))
        try:
            rows, errors = matching.search(req.user, ctx["org"], q)
            key = c.uuid4().hex
            req.session["demand"] = [key, ctx["org"].pk, q]
            ctx.update(
                results=Paginator(rows, 10).get_page(1), errors=errors, matched=True, key=key, q=q
            )
        except ValidationError as e:
            error(req, e)
    return render(req, "search.html", dict(ctx, form=f, lines=lines))


@handle
def detail(req, lid, key):
    ctx = context(req)
    saved = req.session.get("demand")
    c.require(
        ctx["can_rent"] and saved and saved[0] == key and saved[1] == ctx["org"].pk,
        "Hãy tìm lại kho để cập nhật nhu cầu.",
    )
    q = saved[2]
    if req.method == "POST":
        b = booking.request(req.user, ctx["org"], lid, q)
        return redirect("deal", bid=b.pk)
    rows, _ = matching.search(req.user, ctx["org"], q)
    row = next((r for r in rows if r["listing"].pk == lid), None)
    c.require(row, "Kho không còn đáp ứng. Hãy tìm lại.")
    return render(
        req,
        "detail.html",
        dict(
            ctx,
            q=q,
            r=row,
            l=row["listing"],
            metrics=support.metrics(
                Booking.objects.filter(
                    listing__warehouse__organization_id=row["listing"].warehouse.organization_id
                )
            ),
            services=ListingService.objects.filter(listing_id=lid),
            policies=ListingCargoPolicy.objects.filter(listing_id=lid, policy="ACCEPT"),
        ),
    )


@handle
def new_space(req, wid=None):
    ctx = context(req)
    c.allow(ctx["can_host"])
    org = ctx["org"]
    f = (
        forms.Listing(req.POST or None)
        if wid
        else forms.WarehouseForm(req.POST or None, req.FILES or None)
    )
    if req.method == "POST" and f.is_valid():
        with transaction.atomic():
            d = f.cleaned_data
            if wid:
                w = Warehouse.objects.get(pk=wid, organization=org)
                catalog.publish(
                    req.user,
                    w,
                    {k: d[k] for k in f.Meta.fields},
                    d["groups"],
                    d["services"],
                    d["nearby"],
                )
            else:
                w = f.save(commit=False)
                w.organization = org
                w.status = "ACTIVE"
                w.save()
                c.require(d["until"] >= c.today(), "Tài liệu đã hết hạn.")
                WarehouseDocument.objects.create(
                    warehouse=w,
                    file=files.upload(d["file"], req.user),
                    document_type="SAFETY",
                    valid_until=d["until"],
                    status="PENDING_REVIEW",
                )
                return redirect("listing", wid=w.pk)
        return redirect("/workspace/?tab=spaces")
    return render(req, "space.html", dict(ctx, form=f, wid=wid))


@handle
@require_POST
def action(req):
    u = req.user
    ctx = context(req)
    org = ctx["org"]
    d = req.POST
    cmd = d["cmd"]
    pk = int(d.get("pk", 0))
    note = d.get("note", "").strip()
    tab = d.get("tab", "home")
    if cmd in ("document", "staff"):
        c.allow(org)
    if cmd == "switch":
        c.allow(ctx["memberships"].filter(organization_id=pk).exists())
        req.session["org"] = pk
    elif cmd == "read":
        Notification.objects.filter(recipient=u, read_at=None).update(read_at=c.now())
    elif cmd == "document":
        catalog.submit_org(u, org, req.FILES["file"])
    elif cmd == "staff":
        support.staff(u, org, d["email"], d["enabled"] == "yes")
    elif cmd == "verify":
        catalog.verify(u, Organization.objects.get(pk=pk), d["decision"], note)
    elif cmd == "listing":
        catalog.listing_action(u, pk, d["decision"], note)
    elif cmd == "template":
        support.template(u, note)
    elif cmd == "matrix":
        v = c.current(CompatibilityVersion)
        c.require(v.pk == pk)
        support.matrix(
            u,
            {
                (r.group_a_id, r.group_b_id): str(r.pk) in d.getlist("rule")
                for r in CompatibilityRule.objects.filter(version=v)
            },
        )
    elif cmd == "params":
        pv = c.current(ParameterVersion)
        c.require(pv.pk == pk)
        values = {
            f.name: getattr(pv, f.name)
            for f in pv._meta.fields
            if f.name not in ["id", "version_no", "published_at", "created_by", "effective_at"]
        }
        for k in values:
            if k in d:
                values[k] = d[k]
        weights = {
            r.code: {
                k: d[r.code + k]
                for k in [
                    "price_weight",
                    "distance_weight",
                    "fit_weight",
                    "service_weight",
                    "reputation_weight",
                ]
            }
            for r in RankingProfile.objects.filter(parameter_version=pv)
        }
        support.parameters(u, values, weights)
    elif cmd == "follow_up":
        support.follow_up(u, pk, note)
    elif cmd == "close":
        cases.close(u, pk, note)
    elif cmd == "resolve":
        changes.resolve(u, pk)
    elif cmd == "hold_retry":
        cases.retry(u, pk)
    elif cmd == "reconcile":
        provider.reconcile(u, pk)
    elif cmd == "retry":
        settlement.retry(u, pk)
    elif cmd == "hide":
        support.hide(u, pk, note)
    else:
        raise Http404
    messages.success(req, "Đã ghi nhận thay đổi.")
    return redirect("/workspace/?tab=" + tab if tab.isalpha() else "/workspace/")


def parse_ts(value):
    t = parse_datetime(value)
    c.require(t and timezone.is_naive(t), "Ngày giờ chưa hợp lệ.")
    return timezone.make_aware(t)


@handle
def deal(req, bid):
    ctx = context(req)
    u = req.user
    b = get_object_or_404(Booking, pk=bid)
    side = c.party(u, b, "handover")
    can_trade = c.capable(
        u, "trade", b.renter_org if side == "RENTER" else b.listing.warehouse.organization
    )
    items = PaymentScheduleItem.objects.filter(booking=b).order_by("id")
    lines = CargoDeclarationLine.objects.filter(booking=b)
    docs = AgreementDocument.objects.filter(contract__booking=b).order_by("id")
    sessions = HandoverSession.objects.filter(booking=b)
    open_cases = DisputeCase.objects.filter(booking=b)
    proposals = BookingChange.objects.filter(booking=b)
    amendments = Amendment.objects.filter(contract__booking=b)
    if req.method == "POST":
        d = req.POST
        cmd = d["cmd"]
        pk = int(d.get("pk", 0))
        note = d.get("note", "").strip()
        if cmd in ("WITHDRAWN", "REJECTED", "ACCEPTED"):
            booking.respond(u, b.pk, cmd, note)
        elif cmd == "insurance":
            form = forms.Insurance(req.POST, req.FILES)
            c.require(form.is_valid(), "Kiểm tra lại số chứng nhận, giá trị và ngày bảo hiểm.")
            booking.insurance(u, b.pk, form)
        elif cmd == "sign":
            doc = docs.get(pk=pk)
            provider.sign(u, doc.pk)
        elif cmd == "collect":
            provider.collect(u, items.get(pk=pk).pk)
        elif cmd == "cancel":
            booking.cancel(u, b.pk, note)
        elif cmd == "change":
            changes.propose(u, b.pk, note)
        elif cmd == "consent":
            changes.consent(u, proposals.get(pk=pk).pk, d["agree"] == "yes")
        elif cmd == "extend":
            changes.extend(u, b.pk, date.fromisoformat(d["end"]))
        elif cmd == "respond":
            changes.respond(u, amendments.get(pk=pk).pk, d["agree"] == "yes")
        elif cmd == "review":
            support.review(u, b.pk, int(d["score"]), note)
        elif cmd == "propose":
            h.propose(u, b.pk, d["kind"], parse_ts(d["start"]), parse_ts(d["end"]))
        elif cmd == "issue":
            secret = h.issue(u, sessions.get(pk=pk).pk)
            raw = BytesIO()
            qrcode.make(secret).save(raw, format="PNG")
            response = render(
                req,
                "token.html",
                dict(ctx, b=b, code=secret, image=base64.b64encode(raw.getvalue()).decode()),
            )
            response["Cache-Control"] = "no-store"
            return response
        elif cmd == "open":
            h.open_session(u, sessions.get(pk=pk).pk, d["token"].strip(), d["device"])
        elif cmd == "present":
            h.present(u, sessions.get(pk=pk).pk)
        elif cmd == "record":
            rows = {line.pk: (d["qty" + str(line.pk)], d["kg" + str(line.pk)]) for line in lines}
            h.record(
                u,
                sessions.get(pk=pk).pk,
                rows,
                req.FILES.getlist("photos"),
                dict(packaging=d["packaging"], returned="returned" in d),
                note,
            )
        elif cmd == "confirm":
            rev = HandoverRevision.objects.get(pk=pk, session__booking=b)
            h.confirm(u, rev.pk, d["decision"], d["password"], note)
        elif cmd == "escalate_handover":
            h.escalate(u, sessions.get(pk=pk).pk, note)
        elif cmd == "refuse":
            h.reject(u, sessions.get(pk=pk).pk, note)
        elif cmd == "incident":
            cases.incident(u, b.pk, note, req.FILES.get("file"))
        elif cmd == "case":
            item = items.get(pk=int(d["item"])) if d.get("item") else None
            source = Incident.objects.get(pk=int(d["source"]), booking=b) if d.get("source") else None
            cases.dispute(
                u, b.pk, note, int(d["amount"]), req.FILES.get("file"), item=item, source=source
            )
        else:
            raise Http404
        messages.success(req, "Đã ghi nhận. Kiểm tra trạng thái hiện tại bên dưới.")
        return redirect("deal", bid=bid)
    timeline = (
        StatusChangeLog.objects.filter(event__object_type="booking", event__object_id=b.pk)
        .select_related("event")
        .order_by("id")
    )
    for doc in docs:
        doc.sigs = SignatureEvent.objects.filter(document=doc, status="SUCCEEDED")
        doc.ready = (
            doc.draft_file_id
            and not doc.signed_file_id
            and not doc.sigs.filter(party=side).exists()
            and (
                (doc.amendment_id and doc.amendment.status == "AWAITING_SIGNATURES")
                or (not doc.amendment_id and b.status == "ACCEPTED")
            )
        )
    for item in items:
        item.ops = FinancialObligation.objects.filter(schedule_item=item)
        item.late = (
            BusinessEvent.objects.filter(
                object_type="payment_schedule_item", object_id=item.pk, event_type="LATE"
            ).exists()
            and item.status == "OVERDUE"
        )
        for op in item.ops:
            op.attempts = PaymentTransaction.objects.filter(obligation=op).order_by("attempt_no")
        item.commissions = CommissionRevision.objects.filter(commission__schedule_item=item)
    for s in sessions:
        s.rev = HandoverRevision.objects.filter(session=s).order_by("revision_no").last()
        if s.rev:
            s.evidence = HandoverEvidence.objects.filter(revision=s.rev)
            s.rows = HandoverLine.objects.filter(revision=s.rev)
            if s.kind == "CHECK_OUT":
                original = {
                    row.cargo_line_id: row
                    for row in HandoverLine.objects.filter(
                        revision=HandoverRevision.objects.filter(
                            session__booking=b, session__kind="CHECK_IN"
                        )
                        .order_by("revision_no")
                        .last()
                    )
                }
                for row in s.rows:
                    row.delta = row.quantity - original[row.cargo_line_id].quantity
                    row.kg_delta = row.weight_kg - original[row.cargo_line_id].weight_kg
            s.can_vote = not HandoverConfirmation.objects.filter(revision=s.rev, party=side).exists()
            s.votes = HandoverConfirmation.objects.filter(revision=s.rev)
    kind = "CHECK_IN" if b.status == "CONFIRMED" else "CHECK_OUT"
    pending = b.status in ["CONFIRMED", "IN_STORAGE", "TERMINATED"] and not any(
        s.kind == kind
        and s.status not in (None, "EXPIRED")
        and not (s.status == "ISSUED" and s.proposed_end <= c.now())
        for s in sessions
    )
    for s in sessions:
        if (
            s.kind == kind
            and s.status in ("REJECTED_BY_HOST", "ESCALATED")
            and not open_cases.filter(handover_session=s)
            .exclude(status__in=["RESOLVED", "CLOSED"])
            .exists()
        ):
            pending = True
    ctx.update(
        insurance=forms.Insurance(),
        refs=InsuranceReference.objects.filter(contract__booking=b),
        incidents=Incident.objects.filter(booking=b),
        b=b,
        host=side == "HOST",
        trade=can_trade,
        items=items,
        docs=docs,
        timeline=timeline,
        lines=lines,
        sessions=sessions,
        pending=pending,
        kind=kind,
        open_cases=open_cases,
        proposals=proposals,
        amendments=amendments,
        window=cases.window(b),
        today=c.today(),
        contact=b.renter_org if side == "HOST" else b.listing.warehouse.organization,
    )
    return render(req, "deal.html", ctx)


@handle
def dispute(req, pk):
    u = req.user
    ctx = context(req)
    d = get_object_or_404(DisputeCase, pk=pk)
    if not ctx["perms"]["support"]:
        c.party(u, d.booking)
    if req.method == "POST":
        data = req.POST
        cmd = data["cmd"]
        note = data.get("note", "").strip()
        if cmd == "message":
            cases.message(u, pk, note, req.FILES.get("file"))
        elif cmd == "assign":
            cases.assign(u, pk, note)
        elif cmd == "mediate":
            cases.mediate(u, pk, int(data["amount"]), note)
        elif cmd == "withdraw":
            cases.withdraw(u, pk, note)
        elif cmd == "external":
            cases.external(u, pk, int(data["amount"]), note, req.FILES["file"])
        elif cmd == "escalate":
            cases.escalate(u, pk, note)
        elif cmd == "agree":
            cases.consent(u, MediationResult.objects.get(dispute=d, pk=int(data["rid"])).pk)
        else:
            raise Http404
        return redirect("case", pk=pk)
    return render(
        req,
        "case.html",
        dict(
            ctx,
            d=d,
            hold=DisputeHold.objects.filter(dispute=d).first(),
            evidence=DisputeEvidence.objects.filter(dispute=d),
            replies=DisputeMessage.objects.filter(dispute=d),
            result=MediationResult.objects.filter(dispute=d).last(),
        ),
    )


@handle
def edit_space(req, pk, listing=False):
    ctx = context(req)
    c.allow(ctx["can_host"])
    org = ctx["org"]
    if listing:
        obj = get_object_or_404(SpaceListing, pk=pk, warehouse__organization=org)
        form = forms.Revision(req.POST or None, instance=obj)
    else:
        obj = get_object_or_404(Warehouse, pk=pk, organization=org)
        form = forms.WarehouseUpdate(req.POST or None, req.FILES or None, instance=obj)
    if req.method == "POST" and form.is_valid():
        d = form.cleaned_data
        if listing:
            catalog.revise(req.user, org, pk, d)
        else:
            catalog.update_warehouse(req.user, org, pk, d, d.get("file"), d.get("until"), d["kind"])
        return redirect("/workspace/?tab=spaces")
    return render(req, "space.html", dict(ctx, form=form, editing=True))
