from rest_framework.decorators import api_view
from decimal import Decimal
from .models import Order, OrderItem
from .serializers import OrderCreateSerializer
from .view import OrderView
from products.models import Product
from users.auth import jwt_required


class OrderController:
    def __init__(self, view=None):
        self.view = view or OrderView()
    
    def _create_logic(self, request_data):
        serializer = OrderCreateSerializer(data=request_data)
        
        if not serializer.is_valid():
            return self.view.format_error(serializer.errors)
        
        items = serializer.validated_data['items']
        order_items = []
        total = Decimal('0.00')
        
        # Validar e buscar produtos
        for item in items:
            product_id = item['productId']
            quantity = item['quantity']
            
            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return self.view.format_product_not_found(product_id)
            
            item_total = product.preco * quantity
            total += item_total
            
            order_items.append({
                'product': product,
                'quantity': quantity,
                'preco': product.preco
            })
        
        # Calcular total com imposto (10%)
        totalcomimposto = total * Decimal('1.1')
        
        # Criar pedido
        order = Order.objects.create(
            total=total,
            totalcomimposto=totalcomimposto
        )
        
        # Criar itens do pedido
        for item_data in order_items:
            OrderItem.objects.create(
                order=order,
                product=item_data['product'],
                quantity=item_data['quantity'],
                preco=item_data['preco']
            )
        
        # Recarregar o pedido com os itens relacionados
        order = Order.objects.prefetch_related('items__product').get(id=order.id)
        
        return self.view.format_create_success(order)
    
    @staticmethod
    @api_view(['POST'])
    @jwt_required
    def create_order(request):
        controller = OrderController()
        return controller._create_logic(request.data)


def create_order(request):
    return OrderController.create_order(request)

