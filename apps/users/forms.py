from django.contrib.auth.forms import UserCreationForm
from django.conf import settings
from django import forms


class RegisterForm(UserCreationForm):
    class Meta:
        model = settings.AUTH_USER_MODEL
        fields = ["mobile", "first_name", "lastname", "email"]


class ProfileForm(forms.ModelForm):
    class meta:
        model = settings.AUTH_USER_MODEL
        fields = [
            "first_name",
            "lastname",
            "email",
            "birth_date",
            "description",
            "profile_picture",
        ]
        widgets = {"birth_date": forms.DateInput(attrs={"type": "date"})}
