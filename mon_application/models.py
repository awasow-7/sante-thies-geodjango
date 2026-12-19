from django.contrib.gis.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class Commune(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    poly = models.MultiPolygonField(srid=4326, null=True, blank=True)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class Etablissement(models.Model):
    nom = models.CharField(max_length=180)
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)
    commune = models.ForeignKey(
        Commune, on_delete=models.PROTECT, related_name="etablissements", null=True, blank=True
    )
    geom = models.PointField(srid=4326, null=True, blank=True)
    # False pour les données importées (shapefile), True pour celles ajoutées via l'application
    ajoute = models.BooleanField(default=False, editable=False)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return f"{self.nom} ({self.commune})"