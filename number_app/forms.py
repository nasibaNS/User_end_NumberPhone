from django import forms
from .models import User, Phone

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["name", "email", "date_of_birth"]
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date"})
        }


class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = ["phone_number", "user"]


