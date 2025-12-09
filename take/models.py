from django.db import models
from django.db.models import CASCADE


class Photo(models.Model):
    link = models.URLField(unique=True, null=True, blank=True)
    item = models.ForeignKey("Item", on_delete=CASCADE, related_name="photos", null=True, blank=True)

    class Meta:
        db_table = "photos"


class Characteristic(models.Model):
    name = models.CharField(max_length=255, unique=True, null=True, blank=True)
    value = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = "characters"


class Item(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    colour = models.CharField(max_length=100, null=True, blank=True)
    memory = models.CharField(max_length=100, null=True, blank=True)
    seller = models.CharField(max_length=100, null=True, blank=True)
    price = models.DecimalField(max_digits=16, decimal_places=2, null=True, blank=True)
    lower_price = models.DecimalField(max_digits=16, decimal_places=2, null=True, blank=True)

    code = models.CharField(max_length=100, null=True, blank=True)
    reviews_count = models.CharField(max_length=100, null=True, blank=True)
    seria_num = models.CharField(max_length=100, null=True, blank=True)
    diagonal_screen = models.CharField(max_length=100, null=True, blank=True)
    screen_resolution = models.CharField(max_length=100, null=True, blank=True)
    
    characteristics = models.ManyToManyField(Characteristic, related_name="items")

    class Meta:
        db_table = "items"

    def __str__(self):
        return self.title
