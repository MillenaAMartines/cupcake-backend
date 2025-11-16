import pytest
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from users.view import UserView
from users.serializers import UserResponseSerializer

User = get_user_model()


@pytest.mark.django_db
class TestUserView:
    def test_format_register_success(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        token = 'test_token_123'
        response = UserView.format_register_success(user, token)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_201_CREATED
        
        response_data = response.data
        assert 'user' in response_data
        assert 'token' in response_data
        assert 'message' in response_data
        
        assert response_data['token'] == token
        assert response_data['message'] == 'Usuário cadastrado com sucesso'
        
        user_data = response_data['user']
        assert user_data['id'] == user.id
        assert user_data['nome'] == 'João'
        assert user_data['sobrenome'] == 'Silva'
        assert user_data['email'] == 'teste@example.com'
        assert 'password' not in user_data
    
    def test_format_register_success_user_data_structure(self):
        user = User.objects.create_user(
            email='maria@example.com',
            nome='Maria',
            sobrenome='Santos',
            password='senha456'
        )
        
        token = 'another_token'
        response = UserView.format_register_success(user, token)
        
        user_data = response.data['user']
        expected_fields = ['id', 'nome', 'sobrenome', 'email']
        for field in expected_fields:
            assert field in user_data
    
    def test_format_error_default_status(self):
        errors = {'email': ['Este email já está cadastrado.']}
        response = UserView.format_error(errors)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
    
    def test_format_error_custom_status(self):
        errors = {'detail': 'Not found'}
        response = UserView.format_error(errors, status_code=status.HTTP_404_NOT_FOUND)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.data == errors
    
    def test_format_error_multiple_errors(self):
        errors = {
            'email': ['Este campo é obrigatório.'],
            'senha': ['A senha deve ter pelo menos 6 caracteres.']
        }
        response = UserView.format_error(errors)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data == errors
        assert len(response.data) == 2
    
    def test_format_login_success(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        token = 'test_token_123'
        response = UserView.format_login_success(user, token)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_200_OK
        
        response_data = response.data
        assert 'user' in response_data
        assert 'token' in response_data
        assert 'message' in response_data
        
        assert response_data['token'] == token
        assert response_data['message'] == 'Login realizado com sucesso'
        
        user_data = response_data['user']
        assert user_data['id'] == user.id
        assert user_data['nome'] == 'João'
        assert user_data['sobrenome'] == 'Silva'
        assert user_data['email'] == 'teste@example.com'
        assert 'password' not in user_data
    
    def test_format_login_success_user_data_structure(self):
        user = User.objects.create_user(
            email='maria@example.com',
            nome='Maria',
            sobrenome='Santos',
            password='senha456'
        )
        
        token = 'another_token'
        response = UserView.format_login_success(user, token)
        
        user_data = response.data['user']
        expected_fields = ['id', 'nome', 'sobrenome', 'email']
        for field in expected_fields:
            assert field in user_data
    
    def test_format_login_error(self):
        response = UserView.format_login_error()
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        
        response_data = response.data
        assert 'message' in response_data
        assert response_data['message'] == 'Credenciais inválidas'
    
    def test_format_login_error_structure(self):
        response = UserView.format_login_error()
        
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert isinstance(response.data, dict)
        assert 'message' in response.data
        assert response.data['message'] == 'Credenciais inválidas'

