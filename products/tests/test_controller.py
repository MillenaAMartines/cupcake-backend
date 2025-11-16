from unittest.mock import Mock, patch
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory
from products.controller import ProductController


class TestProductController:
    def test_list_logic_success(self):
        mock_product1 = Mock()
        mock_product1.id = 1
        mock_product1.nome = 'Cupcake de Chocolate'
        mock_product1.preco = 5.50
        mock_product1.imagem = 'https://example.com/cupcake1.jpg'
        
        mock_product2 = Mock()
        mock_product2.id = 2
        mock_product2.nome = 'Cupcake de Morango'
        mock_product2.preco = 6.00
        mock_product2.imagem = 'https://example.com/cupcake2.jpg'
        
        mock_products = [mock_product1, mock_product2]
        
        mock_view = Mock()
        expected_response = Response({
            'products': [
                {
                    'id': 1,
                    'nome': 'Cupcake de Chocolate',
                    'preco': '5.50',
                    'imagem': 'https://example.com/cupcake1.jpg'
                },
                {
                    'id': 2,
                    'nome': 'Cupcake de Morango',
                    'preco': '6.00',
                    'imagem': 'https://example.com/cupcake2.jpg'
                }
            ]
        }, status=status.HTTP_200_OK)
        mock_view.format_list_success.return_value = expected_response
        
        with patch('products.controller.Product') as mock_product_model:
            mock_product_model.objects.all.return_value = mock_products
            
            controller = ProductController(view=mock_view)
            response = controller._list_logic()
            
            assert response == expected_response
            mock_product_model.objects.all.assert_called_once()
            mock_view.format_list_success.assert_called_once_with(mock_products)
    
    def test_list_logic_empty_list(self):
        mock_products = []
        
        mock_view = Mock()
        expected_response = Response({
            'products': []
        }, status=status.HTTP_200_OK)
        mock_view.format_list_success.return_value = expected_response
        
        with patch('products.controller.Product') as mock_product_model:
            mock_product_model.objects.all.return_value = mock_products
            
            controller = ProductController(view=mock_view)
            response = controller._list_logic()
            
            assert response == expected_response
            mock_product_model.objects.all.assert_called_once()
            mock_view.format_list_success.assert_called_once_with(mock_products)
    
    def test_list_logic_calls_view_format_list_success(self):
        mock_product = Mock()
        mock_product.id = 1
        mock_product.nome = 'Cupcake'
        mock_product.preco = 5.50
        mock_product.imagem = 'https://example.com/cupcake.jpg'
        
        mock_products = [mock_product]
        
        mock_view = Mock()
        mock_view.format_list_success.return_value = Response({'products': []}, status=status.HTTP_200_OK)
        
        with patch('products.controller.Product') as mock_product_model:
            mock_product_model.objects.all.return_value = mock_products
            
            controller = ProductController(view=mock_view)
            controller._list_logic()
            
            mock_view.format_list_success.assert_called_once_with(mock_products)
    
    def test_list_logic_uses_default_view(self):
        with patch('products.controller.Product') as mock_product_model:
            mock_product_model.objects.all.return_value = []
            
            controller = ProductController()
            
            # Verificar que a view padrão foi criada
            assert controller.view is not None
            assert isinstance(controller.view, type(ProductController().view))
    
    def test_list_products_static_method(self):
        factory = APIRequestFactory()
        request = factory.get('/products')
        
        with patch('products.controller.Product') as mock_product_model:
            mock_products = []
            mock_product_model.objects.all.return_value = mock_products
            
            mock_view = Mock()
            expected_response = Response({'products': []}, status=status.HTTP_200_OK)
            mock_view.format_list_success.return_value = expected_response
            
            with patch('products.controller.ProductView', return_value=mock_view):
                from products.controller import list_products
                response = list_products(request)
                
                assert isinstance(response, Response)
                assert response.status_code == status.HTTP_200_OK
                mock_product_model.objects.all.assert_called_once()
                mock_view.format_list_success.assert_called_once_with(mock_products)

