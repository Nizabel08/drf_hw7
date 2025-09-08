from django import forms
from .models import Users


class UsersForm(forms.ModelForm) :
    class Meta :
        model = Users
        fields = ['name', 'last_name', 'age', 'is_admin']

class ContactForm(forms.Form) :
    ...





