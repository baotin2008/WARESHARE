"""Read-only verification on the running service, including after a paired restore."""
import hashlib

import django
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.management import call_command
from django.db import connection, transaction
from django.test import Client

from .release import check_runtime
from .seed import verify_data
from .start import require_mount


@transaction.atomic
def check_data():
    from market.models import FileAsset
    with connection.cursor() as cursor:
        cursor.execute("SET TRANSACTION READ ONLY")
    check_runtime()
    verify_data()
    count = 0
    for asset in FileAsset.objects.only("storage_key", "sha256", "byte_size").iterator():
        digest = hashlib.sha256()
        size = 0
        with default_storage.open(asset.storage_key, "rb") as stream:
            for chunk in stream.chunks():
                digest.update(chunk)
                size += len(chunk)
        if size != asset.byte_size or digest.hexdigest() != asset.sha256:
            raise RuntimeError("File integrity check failed")
        count += 1
    print(f"PG17, runtime grants, migrations, demo identities and {count} private files verified")


def check_http():
    client = Client()
    for host, proto, path, expected in (
        (settings.PROBE_HOST, "http", "/health/", 200),
        (settings.PROBE_HOST, "http", "/login/", 404),
        (settings.APP_HOST, "http", "/health/", 301),
        (settings.APP_HOST, "https", "/health/", 200),
        (settings.APP_HOST, "https", "/static/wareshare/style.css", 200),
        (settings.APP_HOST, "https", "/static/vendor/bootstrap/bootstrap.min.css", 200),
        (settings.APP_HOST, "https", "/workspace/", 403 if settings.MODE == "serve" else 503),
    ):
        response = client.get(path, HTTP_HOST=host, HTTP_X_FORWARDED_PROTO=proto)
        response.close()
        if response.status_code != expected:
            raise RuntimeError(f"Unexpected HTTP status on {path}: {response.status_code}")
    print("In-process health, SSL redirect, static assets and anonymous access verified")


def main():
    django.setup()
    require_mount(settings.MEDIA_ROOT)
    call_command("check", databases=["default"])
    check_data()
    check_http()


if __name__ == "__main__":
    main()
