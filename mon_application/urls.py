from django.urls import path
from mon_application import views

urlpatterns = [
    path('', views.carte, name='home'),          # l'accueil est la carte, comme chez le prof
    path('carte/', views.carte, name='carte'),
    path('etablissements/', views.etablissement_list, name='etablissement_list'),
    path('detail_etablissements/<int:id>/', views.detail_etablissement, name='detail_etablissement'),
    path('supprimer_etablissement/<int:id>/', views.supprimer_etablissement, name='supprimer_etablissement'),
    path('creer_etablissement/', views.creer_etablissement, name='creer_etablissement'),
]