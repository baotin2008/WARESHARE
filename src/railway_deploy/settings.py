"""Django settings exclusive to the Railway image."""
import os
import re
from pathlib import Path
from django.core.exceptions import ImproperlyConfigured, ValidationError
from django.core.validators import validate_domain_name

from .policy import ACCOUNTS, PRIVILEGED, password_key, select_accounts


def require(condition, name):
    if not condition:
        raise ImproperlyConfigured(f"Invalid or missing Railway setting: {name}")


def hostname(value, name):
    try:
        validate_domain_name(value)
    except ValidationError:
        raise ImproperlyConfigured(f"Invalid hostname: {name}") from None
    require(re.fullmatch(r"[a-z0-9.-]+", value) and not value.endswith("."), name)
    return value


MODE = os.environ.get("CLOUD_MODE")
require(MODE in {"setup", "maintenance", "serve"}, "CLOUD_MODE")
APP_HOST = hostname(os.getenv("APP_HOST") or os.getenv("RAILWAY_PUBLIC_DOMAIN")
                    or os.getenv("RAILWAY_PRIVATE_DOMAIN", ""), "APP_HOST")
PROBE_HOST = "healthcheck.railway.app"
require(APP_HOST != PROBE_HOST, "APP_HOST")
DB_HOST = hostname(os.getenv("DB_HOST", ""), "DB_HOST")
require(DB_HOST.endswith(".railway.internal"), "DB_HOST (private DNS only)")
require(re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_-]{0,62}", os.getenv("DB_NAME", "")), "DB_NAME")
require(len(os.getenv("DJANGO_SECRET_KEY", "")) >= 50, "DJANGO_SECRET_KEY")
require(len(os.getenv("DB_PASSWORD", "")) >= 16, "DB_PASSWORD")
require(os.environ["DB_PASSWORD"] != os.environ["DJANGO_SECRET_KEY"], "independent secrets")
require(not os.getenv("DEMO_PASSWORD"), "remove the shared demo password")
if MODE != "setup":
    for key in ["MIGRATION_PASSWORD", *(password_key(name) for name in ACCOUNTS)]:
        require(not os.getenv(key), f"remove {key} outside setup")
os.environ["DB_USER"] = "wareshare_web"
os.environ["PRIVATE_MEDIA_ROOT"] = "/private_media"

from config.settings import *  # noqa: E402,F403

ALLOWED_HOSTS = [APP_HOST, PROBE_HOST]
CSRF_TRUSTED_ORIGINS = [f"https://{APP_HOST}"]
USE_X_FORWARDED_HOST = False
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
# Trial hosts are short-lived. Do not opt the host into permanent browser preload.
SECURE_HSTS_SECONDS = 3600
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
SECURE_REFERRER_POLICY = "same-origin"
SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = CSRF_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_NAME = "__Host-wareshare-session"
CSRF_COOKIE_NAME = "__Host-wareshare-csrf"
DEBUG = False

db = DATABASES["default"]
db["PORT"] = os.getenv("DB_PORT", "5432")
require(db["PORT"].isdecimal() and 0 < int(db["PORT"]) < 65536, "DB_PORT")
db["OPTIONS"] = {"connect_timeout": 5, "sslmode": "require"}
db["CONN_MAX_AGE"] = 0

DEMO_EMAILS = select_accounts("DEMO_ACCOUNTS", ACCOUNTS - PRIVILEGED)
DEMO_EMAILS |= select_accounts("PRIVILEGED_ACCOUNTS", PRIVILEGED)
AUTHENTICATION_BACKENDS = ["railway_deploy.access.DemoBackend"]
HEARTBEAT = Path("/run/wareshare/worker")
MIDDLEWARE = [
    "railway_deploy.access.Ingress",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    *MIDDLEWARE[1:],
    "railway_deploy.access.DemoAccess",
]
STORAGES["staticfiles"] = {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"}
WHITENOISE_USE_FINDERS = False
WHITENOISE_AUTOREFRESH = False
WHITENOISE_ROOT = None
