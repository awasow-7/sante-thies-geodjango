from django import forms
from leaflet.forms.widgets import LeafletWidget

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
        fields = ['nom', 'categorie', 'commune', 'geom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "le nom de l'établissement"}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            'commune': forms.Select(attrs={'class': 'form-control'}),
            'geom': LeafletWidget(),   # on clique sur la carte pour placer le point
        }
        labels = {'geom': 'Position (cliquez sur la carte)'}