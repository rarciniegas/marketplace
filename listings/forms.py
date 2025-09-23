from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        exclude = ['user', 'date_time', 'created_at']  # these are auto-handled
