from django.forms import ModelForm
from . import models
from django import forms

class Form(ModelForm):
    
    class Meta:
        model = models.Todo
        exclude = ['date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'estimated_end': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'priority': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
        }
        labels = {
            'title': 'Title',
            'description': 'Description',
            'estimated_end': 'Estimated End Date',
            'priority': 'Priority (1-5)',
        }