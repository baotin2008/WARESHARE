import os
from django.core.exceptions import ImproperlyConfigured

PRIVILEGED = frozenset({"admin", "finance", "support"})
ACCOUNTS = PRIVILEGED | {"renter", "host", "other", "staff"}


def password_key(name):
    return f"DEMO_{name.upper()}_PASSWORD"


def select_accounts(key, permitted):
    raw = os.getenv(key, "").strip()
    names = {s.strip() for s in raw.split(",")} if raw else set()
    if not names <= permitted:
        raise ImproperlyConfigured(f"Invalid account list in {key}")
    return {f"{name}@demo.invalid" for name in names}
