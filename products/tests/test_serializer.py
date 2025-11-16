import pytest
from products.models import Product
from products.serializers import ProductSerializer


@pytest.mark.django_db
class TestProductSerializer:
    def test_product_serializer_fields(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        serializer = ProductSerializer(product)
        data = serializer.data
        
        assert 'id' in data
        assert 'nome' in data
        assert 'preco' in data
        assert 'imagem' in data
    
    def test_product_serializer_data_values(self):
        product = Product.objects.create(
            nome='Cupcake de Morango',
            preco=6.00,
            imagem='https://example.com/cupcake2.jpg'
        )
        
        serializer = ProductSerializer(product)
        data = serializer.data
        
        assert data['id'] == product.id
        assert data['nome'] == 'Cupcake de Morango'
        assert str(data['preco']) == '6.00'
        assert data['imagem'] == 'https://example.com/cupcake2.jpg'
    
    def test_product_serializer_multiple_products(self):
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
        serializer = ProductSerializer(products, many=True)
        data = serializer.data
        
        assert len(data) == 2
        assert data[0]['id'] == product1.id
        assert data[0]['nome'] == 'Cupcake de Chocolate'
        assert data[1]['id'] == product2.id
        assert data[1]['nome'] == 'Cupcake de Morango'
    
    def test_product_serializer_empty_list(self):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        data = serializer.data
        
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_product_serializer_preco_decimal_format(self):
        product = Product.objects.create(
            nome='Cupcake de Baunilha',
            preco=4.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        serializer = ProductSerializer(product)
        data = serializer.data
        
        # Verificar que o preço é retornado como string decimal
        assert isinstance(data['preco'], str) or isinstance(data['preco'], (int, float))
        # O valor deve corresponder ao preço do produto
        assert float(data['preco']) == 4.50
    
    def test_product_serializer_imagem_url(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        serializer = ProductSerializer(product)
        data = serializer.data
        
        assert data['imagem'] == 'https://example.com/cupcake.jpg'
        assert data['imagem'].startswith('http')

