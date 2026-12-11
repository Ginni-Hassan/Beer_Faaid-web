from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("marketplace/", views.marketplace, name="marketplace"),
    path("farmers/", views.farmers, name="farmers"),
    path("markets/", views.markets, name="markets"),
    path("community/", views.community, name="community"),
]
