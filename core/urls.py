from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # 👉 ALLAUTH (necesario para account_login, account_logout, etc)
    path("accounts/", include("allauth.urls")),

    # Home
    path("", include("homeApp.urls")),

    # Usuario
    path("usuario/", include("UsuarioApp.urls")),

    # Hospital
    path("hospital/", include("hospital.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
