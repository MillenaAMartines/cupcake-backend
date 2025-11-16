from rest_framework import serializers
from django.contrib.auth import get_user_model
import jwt
from django.conf import settings
from datetime import datetime, timedelta

User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    senha = serializers.CharField(write_only=True, min_length=6)
    
    class Meta:
        model = User
        fields = ('nome', 'sobrenome', 'email', 'senha')
    
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Este email já está cadastrado.")
        return value
    
    def create(self, validated_data):
        senha = validated_data.pop('senha')
        user = User.objects.create_user(
            nome=validated_data['nome'],
            sobrenome=validated_data['sobrenome'],
            email=validated_data['email'],
            password=senha
        )
        return user


class UserResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'nome', 'sobrenome', 'email')


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    senha = serializers.CharField(write_only=True)


def generate_token(user):
    payload = {
        'user_id': user.id,
        'email': user.email,
        'exp': datetime.utcnow() + timedelta(days=7),
        'iat': datetime.utcnow()
    }
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')
    return token

