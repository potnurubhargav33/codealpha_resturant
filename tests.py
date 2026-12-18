from django.test import TestCase
from .models import Dish, Order

class OrderFlowTests(TestCase):
    def setUp(self):
        self.dish = Dish.objects.create(name="Tea", category="Beverages", description="Hot", price=50)
        self.url = f"/cart/{self.dish.pk}/"

    def test_pages_load(self):
        for url in ("/", "/menu/", "/cart/", "/book/"):
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_server_calculates_total(self):
        self.client.post(self.url, {"action": "add"})
        self.client.post(self.url, {"action": "add"})
        self.client.post("/checkout/", {"name": "A", "phone": "9999999999", "takeaway": "on", "total": "1"})
        self.assertEqual(str(Order.objects.get().total), "105.00")

    def test_table_required_and_dashboard_protected(self):
        self.client.post(self.url, {"action": "add"})
        self.client.post("/checkout/", {"name": "A", "phone": "9999999999"})
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(self.client.get("/dashboard/").status_code, 302)
