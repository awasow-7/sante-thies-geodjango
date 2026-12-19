import json

from django.contrib import messages
from django.core.serializers import serialize
from django.db.models import Count
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

from mon_application.models import Categorie, Commune, Etablissement
from mon_application.forms import EtablissementModelForm


def etablissement_list(request):
    etablissements = Etablissement.objects.select_related('categorie', 'commune')
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


def detail_etablissement(request, id):
    etablissement = get_object_or_404(Etablissement.objects.select_related('categorie', 'commune'), id=id)
    point = None
    if etablissement.geom:
        point = {'lat': etablissement.geom.y, 'lon': etablissement.geom.x}
    return render(request, 'detail_etablissement.html', {
        'etablissement': etablissement,
        'point': point,
    })


def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.is_valid():
            etablissement = form.save(commit=False)
            etablissement.ajoute = True      # seuls ces établissements pourront être supprimés
            etablissement.save()
            messages.success(request, f"« {etablissement.nom} » a été ajouté.")
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()
    return render(request, 'creer_etablissement.html', {'form': form})


def supprimer_etablissement(request, id):
    """Demande confirmation (GET) puis supprime (POST)."""
    etablissement = get_object_or_404(Etablissement, id=id)
    if not etablissement.ajoute:
        messages.warning(request, "Seuls les établissements ajoutés dans l'application peuvent être supprimés.")
        return redirect('detail_etablissement', id=etablissement.id)
    if request.method == 'POST':
        nom = etablissement.nom
        etablissement.delete()
        messages.success(request, f"« {nom} » a été supprimé.")
        return redirect('etablissement_list')
    return render(request, 'supprimer_etablissement.html', {'etablissement': etablissement})


def carte(request):
    """Page d'accueil : carte Leaflet (django-leaflet), établissements et communes en GeoJSON."""
    etablissements = Etablissement.objects.filter(geom__isnull=False)
    communes = Commune.objects.filter(poly__isnull=False)

    # serialize('geojson') renvoie une chaîne : on la convertit en dictionnaire
    points = json.loads(serialize(
        'geojson', etablissements, geometry_field='geom',
        fields=('nom', 'categorie', 'commune'),
    ))
    communes_json = json.loads(serialize(
        'geojson', communes, geometry_field='poly', fields=('nom',),
    ))

    return render(request, 'carte.html', {
        'points': points,
        'communes': communes_json,
        'categories': {c.pk: c.nom for c in Categorie.objects.all()},
        'noms_communes': {c.pk: c.nom for c in Commune.objects.all()},
        'totaux': dict(Commune.objects.annotate(n=Count('etablissements')).values_list('pk', 'n')),
        'url_detail': reverse('detail_etablissement', args=[0]),
    })