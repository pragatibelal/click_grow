import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from django.views.decorators.http import require_http_methods
from .forms import NewsletterForm, StrategyCallForm


class HomeView(View):
    def get(self, request):
        return render(request, "home.html", {"is_home": True})


def payload(request):
    """Accept JSON API requests and normal form submissions safely."""
    if request.content_type == "application/json":
        try:
            return json.loads(request.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return None
    return request.POST


@require_http_methods(["GET"])
def current_user(request):
    if not request.user.is_authenticated:
        return JsonResponse({"authenticated": False})
    return JsonResponse({"authenticated": True, "user": {"id": request.user.id, "username": request.user.username, "name": request.user.get_full_name()}})


@require_http_methods(["POST"])
def strategy_call(request):
    data = payload(request)
    if data is None:
        return JsonResponse({"ok": False, "errors": {"body": ["Invalid JSON."]}}, status=400)
    form = StrategyCallForm(data)
    if not form.is_valid():
        return JsonResponse({"ok": False, "errors": form.errors.get_json_data()}, status=400)
    call = form.save()
    return JsonResponse({"ok": True, "message": "Thanks — we’ll be in touch shortly.", "id": call.id}, status=201)


@require_http_methods(["POST"])
def newsletter(request):
    data = payload(request)
    if data is None:
        return JsonResponse({"ok": False, "errors": {"body": ["Invalid JSON."]}}, status=400)
    form = NewsletterForm(data)
    if not form.is_valid():
        return JsonResponse({"ok": False, "errors": form.errors.get_json_data()}, status=400)
    form.save()
    return JsonResponse({"ok": True, "message": "You’re on the growth list."}, status=201)
