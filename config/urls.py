from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def root(request):
    return JsonResponse(
        {
            "message": "Welcome to the Django Notes Demo API",
            "health": "/health/",
            "admin": "/admin/",
            "notes_endpoint": "/api/notes/",
        }
    )


def health_check(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("", root, name="root"),
    path("health/", health_check, name="health"),
    path("admin/", admin.site.urls),
    path("api/notes/", include("notes.urls")),
]
