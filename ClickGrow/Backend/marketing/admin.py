from django.contrib import admin
from .models import NewsletterSubscriber, StrategyCall

admin.site.register(StrategyCall)
admin.site.register(NewsletterSubscriber)
