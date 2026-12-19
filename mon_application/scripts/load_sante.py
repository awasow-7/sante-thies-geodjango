"""Charge les établissements de santé avec LayerMapping.

À lancer APRÈS load_communes :
    python manage.py runscript load_communes
    python manage.py runscript load_sante
"""
from pathlib import Path

from django.contrib.gis.gdal import DataSource
from django.contrib.gis.utils import LayerMapping

from mon_application.models import Categorie, Etablissement

sante_mapping = {
    "nom": "DESIGNATIO",
    "categorie": {"nom": "DESCRIPTIF"},   # clé étrangère : doit déjà exister
    "commune": {"nom": "CCRCA"},          # clé étrangère : doit déjà exister
    "geom": "POINT",
}

sante_shp = Path(__file__).resolve().parent.joinpath(
    "data", "Sante_thies", "sante_thies.shp"
)


def run(verbose=True):
    # LayerMapping ne crée pas les objets liés : on crée d'abord les catégories
    layer = DataSource(str(sante_shp), encoding="utf-8")[0]
    for nom in sorted(set(layer.get_fields("DESCRIPTIF"))):
        Categorie.objects.get_or_create(nom=nom)
    print(f"{Categorie.objects.count()} catégories en base.")

    print("chargement des établissements ... ")
    lm = LayerMapping(Etablissement, sante_shp, sante_mapping, transform=True,
                      encoding="utf-8")
    lm.save(strict=True, verbose=verbose)
    print(f"{Etablissement.objects.count()} établissements en base.")
