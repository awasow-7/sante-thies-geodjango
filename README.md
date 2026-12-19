# Santé Thiès — application GeoDjango

Application web (Django + PostGIS + Leaflet) qui cartographie les établissements de santé
de la région de Thiès par commune : carte interactive avec filtres, liste, détail, création
(position choisie en cliquant sur la carte) et suppression.

## Prérequis
- Python 3.11 à 3.13 (64 bits recommandé)
- PostgreSQL avec l'extension PostGIS
- GDAL/GEOS : sous Windows, installer [QGIS](https://qgis.org) (dossier `bin` utilisé par GeoDjango)

## Installation
```bash
python -m venv .venv
.venv\Scripts\activate            # Windows (PowerShell : .\.venv\Scripts\Activate.ps1)
pip install -r requirements.txt
```

1. Créer une base PostgreSQL `sante_thies`, puis y activer PostGIS : `CREATE EXTENSION postgis;`
2. Copier `.env.example` en `.env` et renseigner les valeurs (mot de passe, chemin de QGIS).
3. Appliquer les migrations :
   ```bash
   python manage.py migrate
   ```
4. Charger les données (couches dans `mon_application/scripts/data/`) :
   ```bash
   python manage.py runscript load_communes
   python manage.py runscript load_sante
   ```
   (`python manage.py runscript vider_donnees` vide les tables avant un rechargement.)
5. Lancer le serveur :
   ```bash
   python manage.py runserver
   ```
   Ouvrir http://127.0.0.1:8000/ (la carte est la page d'accueil).

Optionnel : `python manage.py createsuperuser` pour accéder à `/admin/`,
`python manage.py runscript orm` pour les requêtes spatiales (distance, tampon, etc.).

## Structure
- `mon_application/models.py` : `Categorie`, `Commune` (polygones), `Etablissement` (points)
- `mon_application/scripts/` : chargement des shapefiles (`LayerMapping`), requêtes (`orm.py`)
- `mon_application/static/js/map.js` : carte Leaflet (django-leaflet), couches GeoJSON

## Données
Shapefiles en UTM 28N (EPSG:32628), reprojetés en WGS84 (EPSG:4326) au chargement.
