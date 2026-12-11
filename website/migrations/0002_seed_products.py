from django.db import migrations


PRODUCTS = [
    {
        "name": "Heirloom tomatoes",
        "category": "vegetables",
        "farm_name": "Green Valley Farm",
        "distance_km": 12,
        "price": "3.20",
        "unit": "kg",
        "badge": "Just harvested",
        "image_class": "product-tomatoes",
    },
    {
        "name": "Sweet orchard apples",
        "category": "fruits",
        "farm_name": "Applewood Co-op",
        "distance_km": 8,
        "price": "4.50",
        "unit": "kg",
        "badge": "Organic",
        "image_class": "product-apples",
        "is_organic": True,
    },
    {
        "name": "Golden field wheat",
        "category": "grains",
        "farm_name": "Sunrise Acres",
        "distance_km": 24,
        "price": "2.80",
        "unit": "kg",
        "image_class": "product-wheat",
    },
    {
        "name": "Crisp garden greens",
        "category": "vegetables",
        "farm_name": "Meadow & Root",
        "distance_km": 5,
        "price": "2.10",
        "unit": "bunch",
        "badge": "Picked today",
        "image_class": "product-greens",
    },
]


def seed_products(apps, schema_editor):
    Product = apps.get_model("website", "Product")
    for product in PRODUCTS:
        Product.objects.get_or_create(name=product["name"], defaults=product)


def remove_seed_products(apps, schema_editor):
    Product = apps.get_model("website", "Product")
    Product.objects.filter(name__in=[product["name"] for product in PRODUCTS]).delete()


class Migration(migrations.Migration):
    dependencies = [("website", "0001_initial")]

    operations = [migrations.RunPython(seed_products, remove_seed_products)]
