from datetime import timedelta
from django.contrib.auth import logout
from django.contrib.auth.backends import ModelBackend
from django.db import transaction, connection
from django.utils.crypto import salted_hmac
from django.utils.timezone import now
from market.models import LoginAttempt


class AccountBackend(ModelBackend):
    @transaction.atomic
    def authenticate(self, request, username=None, password=None, **kwargs):
        email = (username or kwargs.get("email", "")).strip().lower()
        key = salted_hmac("login", email, algorithm="sha256").hexdigest()
        with connection.cursor() as cur:
            cur.execute("SELECT pg_advisory_xact_lock(%s)", [int(key[:15], 16)])
        if (
            LoginAttempt.objects.filter(
                account_key_hash=key, succeeded=False, attempted_at__gt=now() - timedelta(minutes=15)
            ).count()
            >= 5
        ):
            return None
        user = super().authenticate(request, username=email, password=password)
        LoginAttempt.objects.create(account_key_hash=key, succeeded=user is not None)
        return user


class Expiry:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            ts = now().timestamp()
            if (
                ts - request.session.setdefault("first_seen", ts) >= 43200
                or ts - request.session.get("seen", ts) >= 1800
            ):
                logout(request)
            else:
                request.session["seen"] = ts
        return self.get_response(request)
