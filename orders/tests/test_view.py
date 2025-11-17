import pytest
from decimal import Decimal
from rest_framework import status
from rest_framework.response import Response
from orders.models import Order, OrderItem
from orders.view import OrderView
from orders.serializers import OrderSerializer
from products.models import Product


@pytest.mark.django_db
class TestOrderView:
    def test_format_create_success(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        # Recarregar o pedido com os itens relacionados
        order = Order.objects.prefetch_related('items__product').get(id=order.id)
        
        response = OrderView.format_create_success(order)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_201_CREATED
        
        response_data = response.data
        assert 'id' in response_data
        assert 'products' in response_data
        assert 'total' in response_data
        assert 'totalcomimposto' in response_data
        
        assert response_data['id'] == order.id
        assert float(response_data['total']) == 5.50
        assert float(response_data['totalcomimposto']) == 6.05
        assert isinstance(response_data['products'], list)
        assert len(response_data['products']) == 1
    
    def test_format_create_success_multiple_items(self):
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
        
        order = Order.objects.create(
            total=Decimal('11.50'),
            totalcomimposto=Decimal('12.65')
        )
        
        OrderItem.objects.create(
            order=order,
            product=product1,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        OrderItem.objects.create(
            order=order,
            product=product2,
            quantity=1,
            preco=Decimal('6.00')
        )
        
        # Recarregar o pedido com os itens relacionados
        order = Order.objects.prefetch_related('items__product').get(id=order.id)
        
        response = OrderView.format_create_success(order)
        
        assert response.status_code == status.HTTP_201_CREATED
        response_data = response.data
        
        assert len(response_data['products']) == 2
        assert response_data['products'][0]['nome'] == 'Cupcake de Chocolate'
        assert response_data['products'][1]['nome'] == 'Cupcake de Morango'
    
    def test_format_create_success_data_structure(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        # Recarregar o pedido com os itens relacionados
        order = Order.objects.prefetch_related('items__product').get(id=order.id)
        
        response = OrderView.format_create_success(order)
        
        response_data = response.data
        expected_fields = ['id', 'products', 'total', 'totalcomimposto']
        for field in expected_fields:
            assert field in response_data
        
        # Verificar estrutura dos produtos
        if response_data['products']:
            product_data = response_data['products'][0]
            product_fields = ['nome', 'id', 'imagem', 'preço', 'quantidade']
            for field in product_fields:
                assert field in product_data
    
    def test_format_error_default_status(self):
        errors = {'items': ['A lista de itens não pode estar vazia.']}
        response = OrderView.format_error(errors)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
    
    def test_format_error_custom_status(self):
        errors = {'detail': 'Not found'}
        response = OrderView.format_error(errors, status_code=status.HTTP_404_NOT_FOUND)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.data == errors
    
    def test_format_error_multiple_errors(self):
        errors = {
            'items': ['A lista de itens não pode estar vazia.'],
            'productId': ['Este campo é obrigatório.']
        }
        response = OrderView.format_error(errors)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
        assert len(response.data) == 2
    
    def test_format_error_empty_dict(self):
        errors = {}
        response = OrderView.format_error(errors)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
    
    def test_format_product_not_found(self):
        product_id = 999
        response = OrderView.format_product_not_found(product_id)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_404_NOT_FOUND
        
        response_data = response.data
        assert 'message' in response_data
        assert response_data['message'] == f'Produto com id {product_id} não encontrado'
    
    def test_format_product_not_found_structure(self):
        product_id = 123
        response = OrderView.format_product_not_found(product_id)
        
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert isinstance(response.data, dict)
        assert 'message' in response.data
        assert response.data['message'] == f'Produto com id {product_id} não encontrado'
    
    def test_format_product_not_found_different_ids(self):
        product_id1 = 1
        product_id2 = 999
        
        response1 = OrderView.format_product_not_found(product_id1)
        response2 = OrderView.format_product_not_found(product_id2)
        
        assert response1.data['message'] == f'Produto com id {product_id1} não encontrado'
        assert response2.data['message'] == f'Produto com id {product_id2} não encontrado'
        assert response1.data['message'] != response2.data['message']

