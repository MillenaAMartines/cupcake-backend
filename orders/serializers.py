from rest_framework import serializers
from .models import Order, OrderItem
from products.models import Product


class OrderItemSerializer(serializers.ModelSerializer):
    nome = serializers.CharField(source='product.nome', read_only=True)
    id = serializers.IntegerField(source='product.id', read_only=True)
    imagem = serializers.URLField(source='product.imagem', read_only=True)
    preço = serializers.DecimalField(source='preco', max_digits=10, decimal_places=2, coerce_to_string=False, read_only=True)
    quantidade = serializers.IntegerField(source='quantity', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ('nome', 'id', 'imagem', 'preço', 'quantidade')


class OrderSerializer(serializers.ModelSerializer):
    products = OrderItemSerializer(source='items', many=True, read_only=True)
    id = serializers.IntegerField()
    total = serializers.DecimalField(max_digits=10, decimal_places=2, coerce_to_string=False)
    totalcomimposto = serializers.DecimalField(max_digits=10, decimal_places=2, coerce_to_string=False)
    
    class Meta:
        model = Order
        fields = ('id', 'products', 'total', 'totalcomimposto')


class OrderItemInputSerializer(serializers.Serializer):
    productId = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)


class OrderCreateSerializer(serializers.Serializer):
    items = OrderItemInputSerializer(many=True)
    
    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("A lista de itens não pode estar vazia.")
        return value

