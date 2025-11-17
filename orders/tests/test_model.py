import pytest
from decimal import Decimal
from django.db import IntegrityError
from orders.models import Order, OrderItem
from products.models import Product


@pytest.mark.django_db
class TestOrder:
    def test_order_creation(self):
        order = Order.objects.create(
            total=Decimal('50.00'),
            totalcomimposto=Decimal('55.00')
        )
        
        assert order.id is not None
        assert order.total == Decimal('50.00')
        assert order.totalcomimposto == Decimal('55.00')
        assert order.created_at is not None
    
    def test_order_str_representation(self):
        order = Order.objects.create(
            total=Decimal('50.00'),
            totalcomimposto=Decimal('55.00')
        )
        
        assert str(order) == f'Pedido #{order.id}'
    
    def test_order_meta_verbose_name(self):
        assert Order._meta.verbose_name == 'Pedido'
        assert Order._meta.verbose_name_plural == 'Pedidos'
    
    def test_order_ordering(self):
        order1 = Order.objects.create(
            total=Decimal('50.00'),
            totalcomimposto=Decimal('55.00')
        )
        
        order2 = Order.objects.create(
            total=Decimal('60.00'),
            totalcomimposto=Decimal('66.00')
        )
        
        orders = Order.objects.all()
        # Ordenação é por -created_at, então o mais recente vem primeiro
        assert orders[0].id >= orders[1].id
    
    def test_order_total_decimal(self):
        order = Order.objects.create(
            total=Decimal('10.99'),
            totalcomimposto=Decimal('12.09')
        )
        
        assert isinstance(order.total, Decimal)
        assert order.total == Decimal('10.99')
    
    def test_order_totalcomimposto_decimal(self):
        order = Order.objects.create(
            total=Decimal('100.00'),
            totalcomimposto=Decimal('110.00')
        )
        
        assert isinstance(order.totalcomimposto, Decimal)
        assert order.totalcomimposto == Decimal('110.00')
    
    def test_order_created_at_auto(self):
        order = Order.objects.create(
            total=Decimal('50.00'),
            totalcomimposto=Decimal('55.00')
        )
        
        assert order.created_at is not None
    
    def test_order_all_fields_required(self):
        # Testar que todos os campos são obrigatórios
        with pytest.raises(Exception):
            Order.objects.create(
                total=Decimal('50.00')
                # Faltando totalcomimposto
            )


@pytest.mark.django_db
class TestOrderItem:
    def test_order_item_creation(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        assert order_item.id is not None
        assert order_item.order == order
        assert order_item.product == product
        assert order_item.quantity == 1
        assert order_item.preco == Decimal('5.50')
    
    def test_order_item_str_representation(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=3,
            preco=Decimal('5.50')
        )
        
        assert str(order_item) == 'Cupcake de Chocolate x3'
    
    def test_order_item_meta_verbose_name(self):
        assert OrderItem._meta.verbose_name == 'Item do Pedido'
        assert OrderItem._meta.verbose_name_plural == 'Itens do Pedido'
    
    def test_order_item_quantity_positive(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('11.00'),
            totalcomimposto=Decimal('12.10')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=2,
            preco=Decimal('5.50')
        )
        
        assert order_item.quantity == 2
        assert order_item.quantity > 0
    
    def test_order_item_preco_decimal(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        assert isinstance(order_item.preco, Decimal)
        assert order_item.preco == Decimal('5.50')
    
    def test_order_item_foreign_key_order(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        assert order_item.order.id == order.id
        assert order_item in order.items.all()
    
    def test_order_item_foreign_key_product(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        assert order_item.product.id == product.id
        assert order_item.product.nome == 'Cupcake de Chocolate'
    
    def test_order_item_cascade_delete(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        order_id = order.id
        order_item_id = order_item.id
        
        # Deletar o pedido deve deletar os itens
        order.delete()
        
        assert not Order.objects.filter(id=order_id).exists()
        assert not OrderItem.objects.filter(id=order_item_id).exists()
    
    def test_order_item_related_name(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('11.00'),
            totalcomimposto=Decimal('12.10')
        )
        
        order_item1 = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        order_item2 = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            preco=Decimal('5.50')
        )
        
        items = order.items.all()
        assert items.count() == 2
        assert order_item1 in items
        assert order_item2 in items
    
    def test_order_item_all_fields_required(self):
        product = Product.objects.create(
            nome='Cupcake de Chocolate',
            preco=Decimal('5.50'),
            imagem='https://example.com/cupcake.jpg'
        )
        
        order = Order.objects.create(
            total=Decimal('5.50'),
            totalcomimposto=Decimal('6.05')
        )
        
        # Testar que todos os campos são obrigatórios
        with pytest.raises(Exception):
            OrderItem.objects.create(
                order=order,
                product=product
                # Faltando quantity e preco
            )

