"""FR-003/006/026/036/060, NFR-013/015."""

from hashlib import sha256
from io import BytesIO
from uuid import uuid4
from PIL import Image
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.http import FileResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .core import *


def store(data, mime, user=None):
    key = default_storage.save(uuid4().hex, ContentFile(data))
    try:
        return FileAsset.objects.create(
            storage_key=key,
            sha256=sha256(data).hexdigest(),
            mime_type=mime,
            byte_size=len(data),
            uploaded_by=user,
        )
    except Exception:
        default_storage.delete(key)
        raise


def upload(f, user, photo=False):
    require(f and 0 < f.size <= 10_000_000, "Tệp thiếu hoặc vượt 10 MB.")
    raw = f.read()
    if raw.startswith(b"%PDF-") and not photo:
        require(
            f.content_type == "application/pdf" and raw.rstrip().endswith(b"%%EOF"), "PDF không hợp lệ."
        )
        return store(raw, "application/pdf", user)
    require(len(raw) <= 5_000_000, "Ảnh vượt 5 MB.")
    try:
        with Image.open(BytesIO(raw)) as im:
            mime = {"PNG": "image/png", "JPEG": "image/jpeg"}.get(im.format)
            require(
                mime and mime == f.content_type and im.width * im.height <= 25000000,
                "Định dạng ảnh không hợp lệ.",
            )
            im.verify()
        with Image.open(BytesIO(raw)) as im:
            im.load()
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError):
        raise ValidationError("Không đọc được ảnh PNG/JPEG.")
    return store(raw, mime, user)


def read(asset):
    with default_storage.open(asset.storage_key) as f:
        data = f.read()
    require(sha256(data).hexdigest() == asset.sha256, "Mã băm tệp không khớp.")
    return data


def can_download(u, a):
    for doc in OrganizationDocument.objects.filter(file=a):
        return capable(u, "verify") or capable(u, "manage", doc.organization)
    for doc in WarehouseDocument.objects.filter(file=a):
        return capable(u, "verify") or capable(u, "publish", doc.warehouse.organization)
    doc = AgreementDocument.objects.filter(Q(draft_file=a) | Q(signed_file=a)).first()
    if doc:
        b = doc.contract.booking
        return any(capable(u, "sign", o) for o in (b.renter_org, b.listing.warehouse.organization))
    for ref in InsuranceReference.objects.filter(file=a):
        b = ref.contract.booking
        return any(capable(u, "trade", o) for o in (b.renter_org, b.listing.warehouse.organization))
    for result in MediationResult.objects.filter(decision_file=a):
        b = result.dispute.booking
        return capable(u, "support") or any(
            capable(u, "trade", o) for o in (b.renter_org, b.listing.warehouse.organization)
        )
    for model, link in [
        (HandoverEvidence, "revision__session__booking"),
        (IncidentEvidence, "incident__booking"),
        (DisputeEvidence, "dispute__booking"),
    ]:
        bid = model.objects.filter(file=a).values_list(link, flat=True).first()
        if bid:
            b = Booking.objects.get(pk=bid)
            return capable(u, "support") or any(
                capable(u, "handover" if model == HandoverEvidence else "trade", o)
                for o in (b.renter_org, b.listing.warehouse.organization)
            )
    return False


@login_required
def download(request, pk):
    a = get_object_or_404(FileAsset, pk=pk)
    allow(can_download(request.user, a))
    try:
        data = read(a)
    except (ValidationError, OSError):
        raise PermissionDenied
    r = FileResponse(
        BytesIO(data),
        as_attachment=True,
        filename=a.sha256 + "." + a.mime_type.split("/")[-1],
        content_type=a.mime_type,
    )
    r["Cache-Control"] = "private, no-store"
    return r
