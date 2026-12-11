from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import BuyerRequest, FarmerProfile, Product


@admin.register(FarmerProfile)
class FarmerProfileAdmin(admin.ModelAdmin):
    list_display = ("farm_name", "location", "phone", "created_at")
    search_fields = ("farm_name", "location", "produce")


@admin.register(BuyerRequest)
class BuyerRequestAdmin(admin.ModelAdmin):
    list_display = ("produce", "quantity", "market", "created_at")
    search_fields = ("produce", "market")
    readonly_fields = ("created_at",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "farm_name", "price", "unit")
    list_filter = ("category", "is_organic")
    search_fields = ("name", "farm_name")
