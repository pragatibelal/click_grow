from django.contrib import admin
from django.urls import include, path
from marketing.views import HomeView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(), name="home"),
    path("accounts/", include("accounts.urls")),
    path("api/", include("marketing.urls")),
]
