from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(widget=forms.EmailInput(attrs={"autocomplete": "email", "placeholder": "you@company.com"}))
    first_name = forms.CharField(max_length=30, required=False, widget=forms.TextInput(attrs={"placeholder": "Your first name"}))

    class Meta:
        model = User
        fields = ("first_name", "username", "email", "password1", "password2")
        widgets = {"username": forms.TextInput(attrs={"autocomplete": "username", "placeholder": "Choose a username"})}

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account already exists for this email.")
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={"autocomplete": "username", "placeholder": "Username"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"autocomplete": "current-password", "placeholder": "Password"}))
