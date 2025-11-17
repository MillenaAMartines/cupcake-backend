import pytest
from unittest.mock import Mock, patch
from decimal import Decimal
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory
from django.contrib.auth import get_user_model
from orders.controller import OrderController
from orders.models import Order, OrderItem
from products.models import Product
from users.serializers import generate_token


User = get_user_model()


@pytest.fixture
def auth_header():
    user = User.objects.create_user(
        nome='Cliente',
        sobrenome='Teste',
        email='cliente@example.com',
        password='senha123'
    )
    token = generate_token(user)
    return {'HTTP_AUTHORIZATION': f'Bearer {token}'}


@pytest.mark.django_db
class TestOrderController:
    def test_create_logic_success(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        request_data = {
            'items': [
                {
                    'productId': product.id,
                    'quantity': 2
                }
            ]
        }
        
        mock_view = Mock()
        expected_response = Response({}, status=status.HTTP_201_CREATED)
        mock_view.format_create_success.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        response = controller._create_logic(request_data)
        
        assert response == expected_response
        assert Order.objects.count() == 1
        assert OrderItem.objects.count() == 1
        
        order = Order.objects.first()
        assert order.total == Decimal('11.00')  # 5.50 * 2
        assert order.totalcomimposto == Decimal('12.10')  # 11.00 * 1.1
        
        order_item = OrderItem.objects.first()
        assert order_item.product == product
        assert order_item.quantity == 2
        assert order_item.preco == Decimal('5.50')
    
    def test_create_logic_multiple_items(self):
        product1 = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake1.jpg'
        )
        
        product2 = Product.objects.create(
            nome='Cupcake de Morango',
            preco=Decimal('6.00'),
            imagem='https://example.com/cupcake2.jpg'
        )
        
        request_data = {
            'items': [
                {
                    'productId': product1.id,
                    'quantity': 2
                },
                {
                    'productId': product2.id,
                    'quantity': 1
                }
            ]
        }
        
        mock_view = Mock()
        expected_response = Response({}, status=status.HTTP_201_CREATED)
        mock_view.format_create_success.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        response = controller._create_logic(request_data)
        
        assert response == expected_response
        assert Order.objects.count() == 1
        assert OrderItem.objects.count() == 2
        
        order = Order.objects.first()
        assert order.total == Decimal('17.00')  # (5.50 * 2) + (6.00 * 1)
        assert order.totalcomimposto == Decimal('18.70')  # 17.00 * 1.1
    
    def test_create_logic_invalid_serializer(self):
        request_data = {
            'items': []
        }
        
        mock_view = Mock()
        expected_response = Response(
            {'items': ['A lista de itens não pode estar vazia.']},
            status=status.HTTP_400_BAD_REQUEST
        )
        mock_view.format_error.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        response = controller._create_logic(request_data)
        
        assert response == expected_response
        mock_view.format_error.assert_called_once()
        assert Order.objects.count() == 0
        assert OrderItem.objects.count() == 0
    
    def test_create_logic_product_not_found(self):
        request_data = {
            'items': [
                {
                    'productId': 999,
                    'quantity': 1
                }
            ]
        }
        
        mock_view = Mock()
        expected_response = Response(
            {'message': 'Produto com id 999 não encontrado'},
            status=status.HTTP_404_NOT_FOUND
        )
        mock_view.format_product_not_found.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        response = controller._create_logic(request_data)
        
        assert response == expected_response
        mock_view.format_product_not_found.assert_called_once_with(999)
        assert Order.objects.count() == 0
        assert OrderItem.objects.count() == 0
    
    def test_create_logic_calculates_total_correctly(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('10.00'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        request_data = {
            'items': [
                {
                    'productId': product.id,
                    'quantity': 3
                }
            ]
        }
        
        mock_view = Mock()
        expected_response = Response({}, status=status.HTTP_201_CREATED)
        mock_view.format_create_success.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        controller._create_logic(request_data)
        
        order = Order.objects.first()
        assert order.total == Decimal('30.00')  # 10.00 * 3
        assert order.totalcomimposto == Decimal('33.00')  # 30.00 * 1.1
    
    def test_create_logic_calls_view_format_create_success(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        request_data = {
            'items': [
                {
                    'productId': product.id,
                    'quantity': 1
                }
            ]
        }
        
        mock_view = Mock()
        expected_response = Response({}, status=status.HTTP_201_CREATED)
        mock_view.format_create_success.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        controller._create_logic(request_data)
        
        mock_view.format_create_success.assert_called_once()
        call_args = mock_view.format_create_success.call_args[0][0]
        assert isinstance(call_args, Order)
    
    def test_create_logic_uses_default_view(self):
        controller = OrderController()
        
        # Verificar que a view padrão foi criada
        assert controller.view is not None
        assert isinstance(controller.view, type(OrderController().view))
    
    def test_create_order_static_method(self, auth_header):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        factory = APIRequestFactory()
        request = factory.post(
            '/orders',
            {
                'items': [
                    {
                        'productId': product.id,
                        'quantity': 1
                    }
                ]
            },
            format='json',
            **auth_header
        )
        
        response = OrderController.create_order(request)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_201_CREATED
        assert Order.objects.count() == 1
        assert OrderItem.objects.count() == 1

    def test_create_order_without_token_returns_401(self):
        factory = APIRequestFactory()
        request = factory.post('/orders', {'items': []}, format='json')

        response = OrderController.create_order(request)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert response.data['message'] == 'Token não fornecido'

    def test_create_order_with_invalid_token_returns_401(self):
        factory = APIRequestFactory()
        request = factory.post(
            '/orders',
            {'items': []},
            format='json',
            HTTP_AUTHORIZATION='Bearer token-invalido'
        )

        response = OrderController.create_order(request)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert response.data['message'] in ['Token inválido', 'Token expirado']
    
    def test_create_logic_saves_order_items_correctly(self):
        product1 = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake1.jpg'
        )
        
        product2 = Product.objects.create(
            nome='Cupcake de Morango',
            preco=Decimal('6.00'),
            imagem='https://example.com/cupcake2.jpg'
        )
        
        request_data = {
            'items': [
                {
                    'productId': product1.id,
                    'quantity': 2
                },
                {
                    'productId': product2.id,
                    'quantity': 3
                }
            ]
        }
        
        mock_view = Mock()
        expected_response = Response({}, status=status.HTTP_201_CREATED)
        mock_view.format_create_success.return_value = expected_response
        
        controller = OrderController(view=mock_view)
        controller._create_logic(request_data)
        
        order = Order.objects.first()
        items = order.items.all()
        
        assert items.count() == 2
        assert items[0].product == product1
        assert items[0].quantity == 2
        assert items[1].product == product2
        assert items[1].quantity == 3

