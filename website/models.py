from django.db import models

# Create your models here.
from django.db import models


class FarmerProfile(models.Model):
    farm_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    location = models.CharField(max_length=120)
    produce = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["farm_name"]

    def __str__(self):
        return self.farm_name


class BuyerRequest(models.Model):
    produce = models.CharField(max_length=200)
    quantity = models.CharField(max_length=80)
    market = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.produce} ({self.quantity})"


class Product(models.Model):
    class Category(models.TextChoices):
        VEGETABLES = "vegetables", "Vegetables"
        FRUITS = "fruits", "Fruits"
        GRAINS = "grains", "Grains"

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=Category.choices)
    farm_name = models.CharField(max_length=120)
    distance_km = models.PositiveSmallIntegerField()
    price = models.DecimalField(max_digits=7, decimal_places=2)
    unit = models.CharField(max_length=30)
    badge = models.CharField(max_length=40, blank=True)
    image_class = models.CharField(max_length=40)
    is_organic = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
