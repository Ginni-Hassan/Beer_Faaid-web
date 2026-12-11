from django.test import TestCase
from django.urls import reverse

from .models import BuyerRequest, FarmerProfile, Product


class SitePageTests(TestCase):
    def test_all_pages_render(self):
        for page in ("home", "marketplace", "farmers", "markets", "community"):
            with self.subTest(page=page):
                response = self.client.get(reverse(page))
                self.assertEqual(response.status_code, 200)

    def test_marketplace_filters_products_from_database(self):
        response = self.client.get(
            reverse("marketplace"),
            {"category": Product.Category.FRUITS},
        )

        self.assertContains(response, "Sweet orchard apples")
        self.assertNotContains(response, "Heirloom tomatoes")

    def test_marketplace_search_uses_database(self):
        response = self.client.get(reverse("marketplace"), {"q": "wheat"})

        self.assertContains(response, "Golden field wheat")
        self.assertNotContains(response, "Sweet orchard apples")


class FarmerFormTests(TestCase):
    def test_valid_farmer_form_saves_profile(self):
        response = self.client.post(
            reverse("farmers"),
            {
                "farm_name": "Green Valley",
                "phone": "+252 61 000 0000",
                "location": "North district",
                "produce": "Tomatoes",
            },
        )

        self.assertRedirects(response, reverse("farmers"))
        self.assertEqual(FarmerProfile.objects.count(), 1)
        self.assertEqual(FarmerProfile.objects.get().farm_name, "Green Valley")

    def test_invalid_farmer_form_does_not_save_profile(self):
        response = self.client.post(reverse("farmers"), {"farm_name": ""})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")
        self.assertEqual(FarmerProfile.objects.count(), 0)


class BuyerRequestFormTests(TestCase):
    def test_valid_buyer_request_saves_and_redirects(self):
        response = self.client.post(
            reverse("markets"),
            {
                "produce": "Tomatoes",
                "quantity": "50 kg",
                "market": "Central Farmers Market",
            },
        )

        self.assertRedirects(response, reverse("markets"))
        self.assertEqual(BuyerRequest.objects.count(), 1)
        self.assertEqual(BuyerRequest.objects.get().produce, "Tomatoes")

    def test_invalid_buyer_request_is_not_saved(self):
        response = self.client.post(reverse("markets"), {"produce": ""})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")
        self.assertContains(response, 'data-has-errors="true"')
        self.assertEqual(BuyerRequest.objects.count(), 0)
