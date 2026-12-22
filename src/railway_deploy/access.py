"""Keep Railway's HTTP probe separate from every browser-facing request."""
import os
import time

from django.conf import settings
from django.http import HttpResponse, HttpResponseForbidden, JsonResponse
from django.utils.deprecation import MiddlewareMixin
from config.urls import health
from identity.auth import AccountBackend


def ready(request):
    if settings.MODE == "serve":
        try:
            age = time.monotonic() - float(settings.HEARTBEAT.read_text())
        except (OSError, ValueError):
            age = float("inf")
        if not 0 <= age <= 120:
            return JsonResponse({"status": "unavailable"}, status=503, headers={"Cache-Control": "no-store"})
    return health(request)


class Ingress:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().lower()
        probe, _, port = host.partition(":")
        if probe == settings.PROBE_HOST and port in ("", "80", "443", os.getenv("PORT")):
            # Terminal response only. No dispatch to sessions, static files or other views.
            if (request.path == "/health/" and request.method in ("GET", "HEAD")
                    and not request.META.get("QUERY_STRING")):
                return ready(request)
            return HttpResponse(status=404)
        if host not in (settings.APP_HOST, settings.APP_HOST + ":443", settings.APP_HOST + ":80"):
            return HttpResponse(status=400)
        proto = request.META.get("HTTP_X_FORWARDED_PROTO")
        if proto not in (None, "http", "https"):
            return HttpResponse(status=400)
        # All public requests, including /health/ and static assets, go through SSL redirect.
        return self.get_response(request)


class DemoBackend(AccountBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        email = (username or kwargs.get("email", "")).strip().lower()
        if email not in settings.DEMO_EMAILS:
            return None
        return super().authenticate(request, username=email, password=password)

    def get_user(self, user_id):
        user = super().get_user(user_id)
        return user if user and user.email in settings.DEMO_EMAILS else None


class DemoAccess(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        name = request.resolver_match.url_name
        if name == "health":
            if request.method not in ("GET", "HEAD"):
                return HttpResponse(status=405)
            return ready(request)
        if settings.MODE != "serve":
            return HttpResponse(status=503, headers={"Cache-Control": "no-store"})
        if name == "register":
            return HttpResponseForbidden("Đăng ký bị khóa trên máy chủ trình diễn.")
        if name in ("home", "login", "logout"):
            return None
        if not request.user.is_authenticated or request.user.email not in settings.DEMO_EMAILS:
            return HttpResponseForbidden("Chức năng dành cho tài khoản được mời.")
        # Existing application RBAC and object-level checks still apply.
        return None
