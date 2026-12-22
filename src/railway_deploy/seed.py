"""One atomic initial seed on a mounted private volume. Never reset existing passwords."""
import os

from django.conf import settings
from django.contrib.auth.password_validation import validate_password
from django.db import connection, transaction

from .policy import ACCOUNTS, password_key
from .release import MIGRATOR, verify_role


def credentials():
    values = {name: os.environ.get(password_key(name), "") for name in ACCOUNTS}
    unique = set(values.values())
    if (len(unique) != len(values)
            or unique.intersection({os.getenv(k) for k in ("DB_PASSWORD", "MIGRATION_PASSWORD", "DJANGO_SECRET_KEY")})
            or any(len(value) < 16 or len(value) > 128 for value in unique)):
        raise RuntimeError("Provide seven independent initial passwords (16–128 characters)")
    for value in unique:
        validate_password(value)
    return values


def verify_data():
    from identity.models import User
    from market.models import FileAsset
    from django.core.files.storage import default_storage
    emails = {name + "@demo.invalid" for name in ACCOUNTS}
    users = User.objects.filter(email__in=emails)
    if users.count() != len(emails) or not all(u.has_usable_password() for u in users):
        raise RuntimeError("Missing demo identities")
    keys = FileAsset.objects.values_list("storage_key", flat=True)
    if not keys.exists() or not all(default_storage.exists(key) for key in keys.iterator()):
        raise RuntimeError("Missing private media. Check the volume and the matching DB backup")


@transaction.atomic
def initialize():
    from identity.models import User
    from market.management.commands.seed_demo import seed

    if settings.MODE != "setup":
        raise RuntimeError("Seed restricted to setup")
    verify_role(MIGRATOR)
    with connection.cursor() as cur:
        cur.execute("SELECT pg_advisory_xact_lock(81230471)")
    if not User.objects.exists():
        values = credentials()
        # None produces unusable password hashes until all seven are set in this transaction.
        seed(None)
        for name, value in values.items():
            user = User.objects.get(email=name + "@demo.invalid")
            user.set_password(value)
            user.save(update_fields=["password"])
    verify_data()


if __name__ == "__main__":
    from .release import configure
    from .start import require_mount

    configure()
    require_mount(settings.MEDIA_ROOT)
    initialize()
    connection.close()
