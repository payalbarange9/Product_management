from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer
from .services import sync_products


class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all().order_by("-created_at")
    serializer_class = ProductSerializer

    @action(detail=False, methods=["post"], url_path="sync")
    def sync(self, request):

        try:
            result = sync_products()

            return Response(
                result,
                status=status.HTTP_200_OK
            )

        except Exception as error:

            return Response(
                {"error": str(error)},
                status=status.HTTP_502_BAD_GATEWAY
            )

