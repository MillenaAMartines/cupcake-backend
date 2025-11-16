import pytest
from django.db import IntegrityError
from products.models import Product


@pytest.mark.django_db
class TestProduct:
    def test_product_creation(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        assert product.id is not None
        assert product.nome == 'Cupcake de Chocolate'
        assert product.preco == 5.50
        assert product.imagem == 'https://example.com/cupcake.jpg'
    
    def test_product_str_representation(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        assert str(product) == 'Cupcake de Chocolate'
    
    def test_product_meta_verbose_name(self):
        assert Product._meta.verbose_name == 'Produto'
        assert Product._meta.verbose_name_plural == 'Produtos'
    
    def test_product_ordering(self):
        product1 = Product.objects.create(
            nome='Cupcake A',
            preco=5.50,
            imagem='https://example.com/cupcake1.jpg'
        )
        
        product2 = Product.objects.create(
            nome='Cupcake B',
            preco=6.00,
            imagem='https://example.com/cupcake2.jpg'
        )
        
        products = Product.objects.all()
        assert products[0].id <= products[1].id
    
    def test_product_nome_max_length(self):
        # Testar que o nome pode ter até 200 caracteres
        long_nome = 'A' * 200
        product = Product.objects.create(
            nome=long_nome,
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        assert product.nome == long_nome
    
    def test_product_preco_decimal(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        assert isinstance(product.preco, type(5.50))  # Decimal ou float
        assert product.preco == 5.50
    
    def test_product_preco_high_precision(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=10.99,
            imagem='https://example.com/cupcake.jpg'
        )
        
        assert product.preco == 10.99
    
    def test_product_imagem_url(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem='https://example.com/cupcake.jpg'
        )
        
        assert product.imagem == 'https://example.com/cupcake.jpg'
        assert len(product.imagem) <= 500
    
    def test_product_imagem_long_url(self):
        long_url = 'https://example.com/' + 'a' * 450
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=5.50,
            imagem=long_url
        )
        
        assert len(product.imagem) <= 500
    
    def test_product_all_fields_required(self):
        # Testar que todos os campos são obrigatórios
        with pytest.raises(Exception):  # Pode ser IntegrityError ou ValidationError
            Product.objects.create(
                nome='Cupcake de Chocolate'
                # Faltando preco e imagem
            )

