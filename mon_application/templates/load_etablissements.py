from mon_application.models import Etablissement, Categorie, commune
from django.contrib.gis.utils import LayerMapping
from pathlib import Path


layer_mapping = {
    "nom" : "DESIGNATIO",
    "categorie" : {"nom": "DESCRIPTIF"},
    "geom": "POINT",
    "commune": {"nom": "CCRCA"},
    }
sante_shp = Path(__file__).parent / 'data' / 'Sante_thies'/ 'sante_thies.shp'
def run():
    #Céer les catégories d'établissements si elles n'existent pas
    Categories = ['Hôpital privé', 'Hôpital public', 'Centre de santé']
    for category in Categories:
        Categorie.objects.get_or_create(nom=category)
    #Charger les données des établissements avec leurs catégories et les coordonnées géographiques
    print('Chargement des établissements de santé...')
    LayerMapping(Etablissement,sante_shp, layer_mapping, transform=True).save(strict=False,)

layer_mapping = {
    "nom": "NOM_COMM",
    "poly": "POLYGON",
    }
commune_shp = Path(__file__).parent / 'data' / 'Com_dept_thies'/ 'Limites_communes_thies.shp'

def run():
    print('Chargement des communes ...')
    LayerMapping(commune, commune_shp, layer_mapping, transform=True).save(strict=False)
