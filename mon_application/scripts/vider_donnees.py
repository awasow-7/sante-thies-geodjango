"""Vide les tables avant un rechargement propre.

    python manage.py runscript vider_donnees
"""
from mon_application.models import Categorie, Commune, Etablissement


def run():
    # ordre important : les clés étrangères sont protégées (PROTECT)
    print("Établissements supprimés :", Etablissement.objects.all().delete()[0])
    print("Communes supprimées      :", Commune.objects.all().delete()[0])
    print("Catégories supprimées    :", Categorie.objects.all().delete()[0])
