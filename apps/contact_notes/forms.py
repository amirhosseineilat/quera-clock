from django import forms
from .models import ContactNote
from django.core.exceptions import ValidationError


class ContactNoteForm(forms.ModelForm):
    class Meta:
        model = ContactNote
        fields = ["name", "email", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 5})}

    def _check_more_that_ten_char(self,message):
        return len(message) > 10

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if not self._check_more_that_ten_char(message):
            raise ValidationError("Message must contain at least 10 characters.")
        return message
