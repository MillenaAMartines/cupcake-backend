import pytest
from rest_framework import serializers
from django.contrib.auth import get_user_model
from users.serializers import UserLoginSerializer, UserRegistrationSerializer, UserResponseSerializer, generate_token
from django.conf import settings
import jwt

User = get_user_model()


@pytest.mark.django_db
class TestUserLoginSerializer:
    def test_login_serializer_valid_data(self):
        data = {
            'email': 'teste@example.com',
            'senha': 'senha123'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert serializer.is_valid()
        assert serializer.validated_data['email'] == 'teste@example.com'
        assert serializer.validated_data['senha'] == 'senha123'
    
    def test_login_serializer_invalid_email(self):
        data = {
            'email': 'invalid-email',
            'senha': 'senha123'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors
    
    def test_login_serializer_missing_email(self):
        data = {
            'senha': 'senha123'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors
    
    def test_login_serializer_missing_senha(self):
        data = {
            'email': 'teste@example.com'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert not serializer.is_valid()
        assert 'senha' in serializer.errors
    
    def test_login_serializer_empty_email(self):
        data = {
            'email': '',
            'senha': 'senha123'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors
    
    def test_login_serializer_empty_senha(self):
        data = {
            'email': 'teste@example.com',
            'senha': ''
        }
        
        serializer = UserLoginSerializer(data=data)
        # CharField do DRF não aceita strings vazias por padrão
        assert not serializer.is_valid()
        assert 'senha' in serializer.errors
    
    def test_login_serializer_email_normalization(self):
        data = {
            'email': 'TESTE@EXAMPLE.COM',
            'senha': 'senha123'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert serializer.is_valid()
        # O serializer não normaliza, mas aceita o email como está
        assert serializer.validated_data['email'] == 'TESTE@EXAMPLE.COM'
    
    def test_login_serializer_senha_is_write_only(self):
        # Verificar que senha não aparece na representação
        data = {
            'email': 'teste@example.com',
            'senha': 'senha123'
        }
        
        serializer = UserLoginSerializer(data=data)
        assert serializer.is_valid()
        
        # Senha deve estar em validated_data mas não deve aparecer na representação
        assert 'senha' in serializer.validated_data
        # Não há representação de saída para UserLoginSerializer, então não testamos isso


@pytest.mark.django_db
class TestUserRegistrationSerializer:
    def test_registration_serializer_valid_data(self):
        data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        assert serializer.is_valid()
    
    def test_registration_serializer_creates_user(self):
        data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        assert serializer.is_valid()
        
        user = serializer.save()
        
        assert user.id is not None
        assert user.nome == 'João'
        assert user.sobrenome == 'Silva'
        assert user.email == 'joao@example.com'
        assert user.check_password('senha123')
    
    def test_registration_serializer_duplicate_email(self):
        User.objects.create_user(
            email='existente@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        data = {
            'nome': 'Maria',
            'sobrenome': 'Santos',
            'email': 'existente@example.com',
            'senha': 'senha456'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        # O validate_email deveria capturar o email duplicado durante is_valid()
        assert not serializer.is_valid()
        assert 'email' in serializer.errors
        # Verifica que há erro no campo email (a mensagem pode variar)
        assert len(serializer.errors['email']) > 0
    
    def test_registration_serializer_short_password(self):
        data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': '12345'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'senha' in serializer.errors


@pytest.mark.django_db
class TestUserResponseSerializer:
    def test_response_serializer_fields(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        serializer = UserResponseSerializer(user)
        data = serializer.data
        
        assert 'id' in data
        assert 'nome' in data
        assert 'sobrenome' in data
        assert 'email' in data
        assert 'password' not in data
        assert 'senha' not in data
    
    def test_response_serializer_data_values(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        serializer = UserResponseSerializer(user)
        data = serializer.data
        
        assert data['id'] == user.id
        assert data['nome'] == 'João'
        assert data['sobrenome'] == 'Silva'
        assert data['email'] == 'teste@example.com'


@pytest.mark.django_db
class TestGenerateToken:
    def test_generate_token_creates_valid_jwt(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        token = generate_token(user)
        
        assert token is not None
        assert isinstance(token, str)
        
        # Decodificar o token para verificar
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        
        assert decoded['user_id'] == user.id
        assert decoded['email'] == user.email
        assert 'exp' in decoded
        assert 'iat' in decoded
    
    def test_generate_token_different_users_different_tokens(self):
        user1 = User.objects.create_user(
            email='user1@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        user2 = User.objects.create_user(
            email='user2@example.com',
            nome='Maria',
            sobrenome='Santos',
            password='senha456'
        )
        
        token1 = generate_token(user1)
        token2 = generate_token(user2)
        
        assert token1 != token2
        
        decoded1 = jwt.decode(token1, settings.SECRET_KEY, algorithms=['HS256'])
        decoded2 = jwt.decode(token2, settings.SECRET_KEY, algorithms=['HS256'])
        
        assert decoded1['user_id'] == user1.id
        assert decoded2['user_id'] == user2.id
        assert decoded1['user_id'] != decoded2['user_id']
    
    def test_generate_token_contains_expiration(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        token = generate_token(user)
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        
        assert 'exp' in decoded
        assert 'iat' in decoded

