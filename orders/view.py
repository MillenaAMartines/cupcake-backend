from rest_framework import status
from rest_framework.response import Response
from .serializers import OrderSerializer


class OrderView:
    @staticmethod
    def format_create_success(order):
        order_data = OrderSerializer(order).data
        
        return Response(order_data, status=status.HTTP_201_CREATED)
    
    @staticmethod
    def format_error(errors, status_code=status.HTTP_400_BAD_REQUEST):
        return Response(errors, status=status_code)
    
    @staticmethod
    def format_product_not_found(product_id):
        return Response(
            {'message': f'Produto com id {product_id} não encontrado'},
            status=status.HTTP_404_NOT_FOUND
        )

