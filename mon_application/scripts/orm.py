"""Requêtes spatiales (comme scripts/orm.py du dépôt du prof).

    python manage.py runscript orm
"""
from django.contrib.gis.db.models.functions import Distance
from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from django.db.models import Count

from mon_application.models import Commune, Etablissement


def run():
    # point de référence : centre de Thiès (longitude, latitude)
    p1 = Point(-16.9617082, 14.790804, srid=4326)

    print("Challenge 1 - commune qui contient le point :")
    for c in Commune.objects.filter(poly__contains=p1):
        print("  -", c.nom)

    print("\nChallenge 3 - nombre d'établissements par commune :")
    for c in Commune.objects.annotate(n=Count("etablissements")).order_by("-n"):
        print(f"  - {c.nom} : {c.n}")

    print("\nChallenge 4 - établissements à moins de 3 km, du plus proche au plus loin :")
    proches = (
        Etablissement.objects.filter(geom__distance_lte=(p1, D(km=3)))
        .annotate(distance=Distance("geom", p1))
        .order_by("distance")
    )
    for e in proches[:10]:
        print(f"  - {e.nom} ({round(e.distance.m)} m)")
    print("  total :", proches.count())

    print("\nChallenge 5 - établissements dans un tampon de 2 km (calculé en UTM 28N) :")
    zone = p1.transform(32628, clone=True).buffer(2000)
    print("  total :", Etablissement.objects.filter(geom__intersects=zone).count())
