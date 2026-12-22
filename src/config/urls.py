from django.db import Error, connection
from django.http import JsonResponse
from django.urls import path
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe


@never_cache
@require_safe
def health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            ready = cursor.fetchone() == (1,)
    except Error:
        ready = False
    if not ready:
        return JsonResponse({"status": "unavailable"}, status=503)
    return JsonResponse({"status": "ok"})


from django.contrib.auth.views import LoginView, LogoutView
from market.files import download

urlpatterns = [
    path("health/", health, name="health"),
    path("files/<int:pk>/", download),
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
from market import views as v

urlpatterns += [
    path("", v.home, name="home"),
    path("register/", v.register, name="register"),
    path("workspace/", v.workspace, name="workspace"),
    path("workspace/action/", v.action, name="action"),
    path("search/", v.search, name="search"),
    path("spaces/<int:lid>/<slug:key>/", v.detail, name="detail"),
    path("warehouse/<int:pk>/edit/", v.edit_space),
    path("listing/<int:pk>/edit/", v.edit_space, {"listing": True}),
    path("warehouse/new/", v.new_space, name="warehouse"),
    path("warehouse/<int:wid>/new/", v.new_space, name="listing"),
    path("booking/<int:bid>/", v.deal, name="deal"),
    path("case/<int:pk>/", v.dispute, name="case"),
]
