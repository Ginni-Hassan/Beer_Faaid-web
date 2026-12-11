from django import forms

from .models import BuyerRequest, FarmerProfile


class FarmerProfileForm(forms.ModelForm):
    class Meta:
        model = FarmerProfile
        fields = ["farm_name", "phone", "location", "produce"]
        widgets = {
            "farm_name": forms.TextInput(attrs={"placeholder": "Green Valley Farm"}),
            "phone": forms.TelInput(attrs={"placeholder": "+252 61 000 0000"}),
            "location": forms.TextInput(attrs={"placeholder": "Village or city"}),
            "produce": forms.TextInput(attrs={"placeholder": "Vegetables, fruits..."}),
        }


class BuyerRequestForm(forms.ModelForm):
    class Meta:
        model = BuyerRequest
        fields = ["produce", "quantity", "market"]
        widgets = {
            "produce": forms.TextInput(attrs={"placeholder": "Tomatoes, apples"}),
            "quantity": forms.TextInput(attrs={"placeholder": "50 kg"}),
            "market": forms.TextInput(attrs={"placeholder": "Central Farmers Market"}),
        }
