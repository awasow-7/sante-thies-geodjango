"""Charge les polygones des communes avec LayerMapping (comme load_admin_limit.py du prof).

    python manage.py runscript load_communes
"""
from pathlib import Path

from django.contrib.gis.utils import LayerMapping

from mon_application.models import Commune

commune_mapping = {
    "nom": "NOM_COMM",
    "poly": "MULTIPOLYGON",   # les polygones du .shp sont convertis en multipolygones
}

commune_shp = Path(__file__).resolve().parent.joinpath(
    "data", "Com_dept_Thies", "Limites_communes_thies.shp"
)

# Deux communes sont écrites autrement dans la couche des établissements (champ CCRCA).
# On les renomme pour que la clé étrangère de load_sante.py trouve une correspondance exacte.
RENOMMAGES = {
    "TASSETTE": "TASSETE",
    "KEUR MOUSSEU (KEUR MOUSSA)": "KEUR MOUSSA",
}


def run(verbose=True):
    print("chargement des communes ... ")
    # transform=True : UTM 28N (EPSG:32628) du .shp -> WGS84 (EPSG:4326) du modèle
    lm = LayerMapping(Commune, commune_shp, commune_mapping, transform=True,
                      encoding="utf-8", unique="nom")
    lm.save(strict=True, verbose=verbose)

    for ancien, nouveau in RENOMMAGES.items():
        n = Commune.objects.filter(nom=ancien).update(nom=nouveau)
        if n:
            print(f"commune renommée : {ancien} -> {nouveau}")

    print(f"{Commune.objects.count()} communes en base.")
