from django import forms
from .models import NewsletterSubscriber, StrategyCall


class StrategyCallForm(forms.ModelForm):
    class Meta:
        model = StrategyCall
        fields = ("name", "email", "company", "monthly_revenue", "message")


class NewsletterForm(forms.ModelForm):
    class Meta:
        model = NewsletterSubscriber
        fields = ("email",)
