from django import forms
from .models import Town, Sector

class TownForm(forms.ModelForm):
    class Meta:
        model = Town
        fields = ['name']

class SectorForm(forms.ModelForm):
    class Meta:
        model = Sector
        fields = ['name']
