import pytest
from rest_framework import status
from rest_framework.response import Response
from products.models import Product
from products.view import ProductView
from products.serializers import ProductSerializer


@pytest.mark.django_db
class TestProductView:
    def test_format_list_success(self):
        product1 = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake1.jpg'
        )
        
        product2 = Product.objects.create(
            nome='Cupcake de Morango',
            preco=6.00,
            imagem='https://example.com/cupcake2.jpg'
        )
        
        products = Product.objects.all()
        response = ProductView.format_list_success(products)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_200_OK
        
        response_data = response.data
        assert 'products' in response_data
        assert isinstance(response_data['products'], list)
        assert len(response_data['products']) == 2
        
        product_data_1 = response_data['products'][0]
        assert product_data_1['id'] == product1.id
        assert product_data_1['nome'] == 'Cupcake de Chocolate'
        assert str(product_data_1['preco']) == '5.50'
        assert product_data_1['imagem'] == 'https://example.com/cupcake1.jpg'
        
        product_data_2 = response_data['products'][1]
        assert product_data_2['id'] == product2.id
        assert product_data_2['nome'] == 'Cupcake de Morango'
        assert str(product_data_2['preco']) == '6.00'
        assert product_data_2['imagem'] == 'https://example.com/cupcake2.jpg'
    
    def test_format_list_success_empty_list(self):
        products = Product.objects.all()
        response = ProductView.format_list_success(products)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_200_OK
        
        response_data = response.data
        assert 'products' in response_data
        assert isinstance(response_data['products'], list)
        assert len(response_data['products']) == 0
    
    def test_format_list_success_single_product(self):
        product = Product.objects.create(
            nome='Cupcake de Baunilha',
            preco=4.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        products = Product.objects.filter(id=product.id)
        response = ProductView.format_list_success(products)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_200_OK
        
        response_data = response.data
        assert 'products' in response_data
        assert len(response_data['products']) == 1
        
        product_data = response_data['products'][0]
        assert product_data['id'] == product.id
        assert product_data['nome'] == 'Cupcake de Baunilha'
        assert str(product_data['preco']) == '4.50'
        assert product_data['imagem'] == 'https://example.com/cupcake.jpg'
    
    def test_format_list_success_product_data_structure(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        products = Product.objects.filter(id=product.id)
        response = ProductView.format_list_success(products)
        
        product_data = response.data['products'][0]
        expected_fields = ['id', 'nome', 'preco', 'imagem']
        for field in expected_fields:
            assert field in product_data
    
    def test_format_error_default_status(self):
        errors = {'detail': 'Erro ao processar requisição'}
        response = ProductView.format_error(errors)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
    
    def test_format_error_custom_status(self):
        errors = {'detail': 'Not found'}
        response = ProductView.format_error(errors, status_code=status.HTTP_404_NOT_FOUND)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.data == errors
    
    def test_format_error_multiple_errors(self):
        errors = {
            'nome': ['Este campo é obrigatório.'],
            'preco': ['Este campo é obrigatório.']
        }
        response = ProductView.format_error(errors)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
        assert len(response.data) == 2
    
    def test_format_details_success(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        response = ProductView.format_details_success(product)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_200_OK
        
        response_data = response.data
        assert 'product' in response_data
        
        product_data = response_data['product']
        assert product_data['id'] == product.id
        assert product_data['nome'] == 'Cupcake de Chocolate'
        assert str(product_data['preco']) == '5.50'
        assert product_data['imagem'] == 'https://example.com/cupcake.jpg'
    
    def test_format_details_success_product_data_structure(self):
        product = Product.objects.create(
            nome='Cupcake de Morango',
            preco=6.00,
            imagem='https://example.com/cupcake2.jpg'
        )
        
        response = ProductView.format_details_success(product)
        
        product_data = response.data['product']
        expected_fields = ['id', 'nome', 'preco', 'imagem']
        for field in expected_fields:
            assert field in product_data
    
    def test_format_not_found(self):
        response = ProductView.format_not_found()
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_404_NOT_FOUND
        
        response_data = response.data
        assert 'message' in response_data
        assert response_data['message'] == 'Produto não encontrado'
    
    def test_format_not_found_structure(self):
        response = ProductView.format_not_found()
        
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert isinstance(response.data, dict)
        assert 'message' in response.data
        assert response.data['message'] == 'Produto não encontrado'

