from rest_framework import status
from rest_framework.response import Response
from .serializers import ProductSerializer


class ProductView:
    @staticmethod
    def format_list_success(products):
        products_data = ProductSerializer(products, many=True).data
        
        return Response({
            'products': products_data
        }, status=status.HTTP_200_OK)
    
    @staticmethod
    def format_error(errors, status_code=status.HTTP_400_BAD_REQUEST):
        return Response(errors, status=status_code)

