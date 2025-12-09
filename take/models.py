from django.db import models
from django.db.models import CASCADE


class Photo(models.Model):
    link = models.URLField(unique=True)
    item = models.ForeignKey("Item", on_delete=CASCADE, related_name="photos")

    class Meta:
        db_table = "photos"


class Characteristic(models.Model):
    name = models.CharField(unique=True)
    value = models.CharField()

    class Meta:
        db_table = "characters"


class Item(models.Model):
    title = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    memory = models.CharField(max_length=100)
    seller = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=16, decimal_places=2)
    lower_price = models.DecimalField(max_digits=16, decimal_places=2, null=True, blank=True)

    code = models.CharField(max_length=100)
    reviews_count = models.CharField(max_length=100)
    seria_num = models.CharField(max_length=100)
    diagonal_screen = models.CharField(max_length=100)
    screen_resolution = models.CharField(max_length=100)
    
    characteristics = models.ManyToManyField(Characteristic, related_name="items")

    class Meta:
        db_table = "items"

    def __str__(self):
        return self.title
