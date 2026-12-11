from django.contrib import messages
from django.db.models import Q
from django.shortcuts import redirect, render

from .forms import BuyerRequestForm, FarmerProfileForm
from .models import FarmerProfile, Product


def home(request):
    return render(request, "website/index.html")


def marketplace(request):
    products = Product.objects.all()
    category = request.GET.get("category", "all")
    search_query = request.GET.get("q", "").strip()

    if category in Product.Category.values:
        products = products.filter(category=category)
    elif category != "all":
        category = "all"
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query)
            | Q(category__icontains=search_query)
            | Q(farm_name__icontains=search_query)
        )

    return render(
        request,
        "website/marketplace.html",
        {
            "products": products,
            "active_category": category,
            "search_query": search_query,
        },
    )


def farmers(request):
    farmer_form = FarmerProfileForm(
        request.POST if request.method == "POST" else None
    )
    if request.method == "POST":
        if farmer_form.is_valid():
            farmer_form.save()
            messages.success(request, "Farmer profile created successfully.")
            return redirect("farmers")

    return render(
        request,
        "website/farmers.html",
        {
            "farmer_form": farmer_form,
            "farmers": FarmerProfile.objects.all(),
        },
    )


def markets(request):
    buyer_form = BuyerRequestForm(
        request.POST if request.method == "POST" else None
    )
    if request.method == "POST":
        if buyer_form.is_valid():
            buyer_form.save()
            messages.success(request, "Buyer request sent to nearby farmers.")
            return redirect("markets")

    return render(
        request,
        "website/markets.html",
        {"buyer_form": buyer_form},
    )


def community(request):
    return render(request, "website/community.html")
