from django.contrib import admin
from leaflet.admin import LeafletGeoAdmin

from mon_application.models import Categorie, Commune, Etablissement

admin.site.register(Categorie)


@admin.register(Commune)
class CommuneAdmin(LeafletGeoAdmin):
    list_display = ('nom',)


@admin.register(Etablissement)
class EtablissementAdmin(LeafletGeoAdmin):
    list_display = ('nom', 'categorie', 'commune')
    list_filter = ('categorie', 'commune')
    search_fields = ('nom',)