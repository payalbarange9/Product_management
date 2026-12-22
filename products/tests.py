from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse

from .models import Product


class ProductAPITestCase(APITestCase):

    def setUp(self):
        self.product = Product.objects.create(
            external_id=999,
            title="Samsung Galaxy",
            description="Samsung smartphone",
            category="smartphones",
            price=50000,
            stock=10,
            brand="Samsung"
        )

    def test_product_list(self):

        url = reverse("products-list")

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)


    def test_product_detail(self):

        url = reverse(
            "products-detail",
            args=[self.product.id]
        )

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["title"],
            "Samsung Galaxy"
        )
