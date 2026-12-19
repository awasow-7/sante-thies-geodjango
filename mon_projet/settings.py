"""
Django settings for mon_projet project (GeoDjango + django-leaflet).

Les valeurs sensibles (clé secrète, mot de passe de la base) sont lues dans le fichier .env
placé à côté de manage.py. Voir .env.example.
"""
import os
from glob import glob
from pathlib import Path

import environ

# Chemins du projet : BASE_DIR / 'sous-dossier'
BASE_DIR = Path(__file__).resolve().parent.parent

# Variables d'environnement lues depuis .env
env = environ.Env()
environ.Env.read_env(BASE_DIR / '.env')


# --- GDAL / GEOS pour GeoDjango sous Windows (fournis par QGIS) ---------------------------
# Sous Linux/macOS ce bloc est ignoré. Le chemin de QGIS peut être changé dans .env.
OSGEO4W = env('OSGEO4W_ROOT', default=r'C:\Program Files\QGIS 3.34.3')
if os.name == 'nt' and os.path.isdir(OSGEO4W):
    os.environ['OSGEO4W_ROOT'] = OSGEO4W
    os.environ['GDAL_DATA'] = os.path.join(OSGEO4W, 'share', 'gdal')
    os.environ['PROJ_LIB'] = os.path.join(OSGEO4W, 'share', 'proj')
    os.environ['PATH'] = os.path.join(OSGEO4W, 'bin') + os.pathsep + os.environ['PATH']
    # trouve automatiquement gdal308.dll, gdal309.dll, etc. selon la version de QGIS
    GDAL_LIBRARY_PATH = glob(os.path.join(OSGEO4W, 'bin', 'gdal[0-9]*.dll'))[0]
    GEOS_LIBRARY_PATH = os.path.join(OSGEO4W, 'bin', 'geos_c.dll')


# --- Sécurité -------------------------------------------------------------------------------
# La clé secrète vient du fichier .env (SECRET_KEY=...). Ne la mettez jamais dans le code.
SECRET_KEY = env('SECRET_KEY', default='django-insecure-cle-de-developpement-a-remplacer')

# Ne jamais laisser DEBUG=True en production
DEBUG = env.bool('DEBUG', default=True)

ALLOWED_HOSTS = []

# Nécessaire pour que les fonds de carte OpenStreetMap acceptent les requêtes (sinon erreur 403)
SECURE_REFERRER_POLICY = 'strict-origin-when-cross-origin'

# Avertissement gis.W001 (GDAL < 3.9) sans conséquence en local ; décommenter pour le masquer :
# SILENCED_SYSTEM_CHECKS = ['gis.W001']


# --- Applications ---------------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.gis',      # partie géospatiale de Django
    'leaflet',                 # django-leaflet : cartes et widget de saisie de position
    'django_bootstrap5',
    'django_extensions',       # commande runscript
    'mon_application',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'mon_projet.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'mon_projet.wsgi.application'


# --- Base de données (PostgreSQL + PostGIS), valeurs lues dans .env -------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        'NAME': env('DB_NAME'),
        'USER': env('DB_USER'),
        'PASSWORD': env('DB_PASSWORD'),
        'HOST': env('DB_HOST', default='localhost'),
        'PORT': env('DB_PORT', default='5432'),
    }
}


# --- Validation des mots de passe -----------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# --- Internationalisation -------------------------------------------------------------------
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Dakar'
USE_I18N = True
USE_TZ = True


# --- Fichiers statiques (CSS, JavaScript, images) -------------------------------------------
STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# --- django-leaflet -------------------------------------------------------------------------
LEAFLET_CONFIG = {
    # (min_lon, min_lat, max_lon, max_lat) : emprise du Sénégal
    'SPATIAL_EXTENT': (-18.5, 11, -11, 18),
    'DEFAULT_CENTER': (14.79, -16.93),   # (latitude, longitude) : Thiès
    'DEFAULT_ZOOM': 11,
    'FORCE_IMAGE_PATH': True,            # icônes des marqueurs servies par les fichiers statiques
    'MINIMAP': False,
    'RESET_VIEW': False,
    'PLUGINS': {
        'LocateControl': {
            'css': ['https://cdn.jsdelivr.net/npm/leaflet.locatecontrol/dist/L.Control.Locate.min.css'],
            'js': ['https://cdn.jsdelivr.net/npm/leaflet.locatecontrol/dist/L.Control.Locate.min.js'],
            'auto-include': False,
        },
        'Draw': {
            'css': ['https://cdnjs.cloudflare.com/ajax/libs/leaflet.draw/0.4.2/leaflet.draw.css'],
            'js': ['https://cdnjs.cloudflare.com/ajax/libs/leaflet.draw/0.4.2/leaflet.draw.js'],
            'auto-include': False,
        },
    },
    'TILES': [
        ('OpenStreetMap', 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
         {'maxZoom': 19, 'attribution': '&copy; OpenStreetMap contributors'}),
        ('OpenTopoMap', 'https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png',
         {'maxZoom': 17, 'attribution': 'Map data: &copy; OpenStreetMap contributors, SRTM | Style: OpenTopoMap'}),
        ('Satellite', 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
         {'maxZoom': 18, 'attribution': 'Tiles &copy; Esri'}),
    ],
}