from django.forms import ModelForm

from django import forms
from . import models

class Form(ModelForm):
    
    class Meta:
        model = models.Contact
        exclude = ('date',)

        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre"}),
            "last_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Apellido"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "Teléfono"}),
            "mobile": forms.TextInput(attrs={"class": "form-control", "placeholder": "Móvil"}),
            "company": forms.TextInput(attrs={"class": "form-control", "placeholder": "Empresa"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Notas"}),
        }
        labels = {
            "name": "Nombre",
            "last_name": "Apellido",
            "phone": "Teléfono",
            "mobile": "Móvil",
            "company": "Empresa",
            "notes": "Notas",
        }
