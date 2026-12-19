"""Affiche les informations des couches shapefile (champs, projection, type, nombre).

    python manage.py runscript explore_couche
"""
from pathlib import Path

from django.contrib.gis.gdal import DataSource

DATA = Path(__file__).resolve().parent / "data"

COUCHES = {
    "établissements de santé": DATA / "Sante_thies" / "sante_thies.shp",
    "communes": DATA / "Com_dept_Thies" / "Limites_communes_thies.shp",
}


def run(verbose=True):
    for nom, chemin in COUCHES.items():
        layer = DataSource(str(chemin), encoding="utf-8")[0]
        print(f"couche {nom} :")
        print("  champs   :", layer.fields)
        print("  projection:", layer.srs.name, f"(EPSG:{layer.srs.srid})")
        print("  géométrie:", layer.geom_type)
        print("  entités  :", layer.num_feat)
        print("  emprise  :", layer.extent.tuple, "\n")
