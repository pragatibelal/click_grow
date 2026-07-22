from django.urls import path
from . import views

app_name = "marketing"
urlpatterns = [
    path("auth/me/", views.current_user, name="current-user"),
    path("strategy-calls/", views.strategy_call, name="strategy-call"),
    path("newsletter/", views.newsletter, name="newsletter"),
]
