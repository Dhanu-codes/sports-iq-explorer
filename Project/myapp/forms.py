# myapp/forms.py
from django import forms
from .models import Sports

class SportsForm(forms.ModelForm):
    class Meta:
        model = Sports
        fields = ['name', 'content']  # Add the fields from your model here
