from django import forms
from .models import Etablissement, Categorie


class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom']


class EtablissementForm(forms.ModelForm):
    class Meta:
        model = Etablissement
        fields = ['nom', 'categorie']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
        }
class EtablissementModelForm(forms.ModelForm):
    class Meta:
        model = Etablissement
        fields = ['nom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control' ,'placeholder': 'le nom de l\'établissement'}),
            
        }   
