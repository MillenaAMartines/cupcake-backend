import pytest
from unittest.mock import Mock, patch
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from users.controller import UserController

User = get_user_model()


@pytest.mark.django_db
class TestUserController:
    def test_register_success(self):
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        request = Mock()
        request.data = request_data
        
        response = UserController.register(request)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_201_CREATED
        
        response_data = response.data
        assert 'user' in response_data
        assert 'token' in response_data
        assert 'message' in response_data
        
        user_data = response_data['user']
        assert user_data['nome'] == 'João'
        assert user_data['sobrenome'] == 'Silva'
        assert user_data['email'] == 'joao@example.com'
        
        assert User.objects.filter(email='joao@example.com').exists()
    
    def test_register_invalid_data(self):
        request_data = {
            'nome': '',
            'sobrenome': 'Silva',
            'email': 'invalid-email',
            'senha': '123'
        }
        
        request = Mock()
        request.data = request_data
        
        response = UserController.register(request)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'errors' in response.data or len(response.data) > 0
        
        assert not User.objects.filter(email='invalid-email').exists()
    
    def test_register_duplicate_email(self):
        User.objects.create_user(
            email='existente@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        request_data = {
            'nome': 'Maria',
            'sobrenome': 'Santos',
            'email': 'existente@example.com',
            'senha': 'senha456'
        }
        
        request = Mock()
        request.data = request_data
        
        response = UserController.register(request)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        
        user_count = User.objects.filter(email='existente@example.com').count()
        assert user_count == 1
    
    def test_register_short_password(self):
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': '12345'
        }
        
        request = Mock()
        request.data = request_data
        
        response = UserController.register(request)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        
        assert not User.objects.filter(email='joao@example.com').exists()
    
    def test_register_missing_fields(self):
        request_data = {
            'nome': 'João',
            'email': 'joao@example.com'
        }
        
        request = Mock()
        request.data = request_data
        
        response = UserController.register(request)
        
        assert isinstance(response, Response)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
    
    @patch('users.controller.generate_token')
    @patch('users.controller.UserView.format_register_success')
    def test_register_calls_generate_token(self, mock_format_success, mock_generate_token):
        mock_generate_token.return_value = 'mocked_token'
        mock_format_success.return_value = Response({'success': True}, status=status.HTTP_201_CREATED)
        
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        request = Mock()
        request.data = request_data
        
        UserController.register(request)
        
        mock_generate_token.assert_called_once()
        mock_format_success.assert_called_once()
    
    @patch('users.controller.UserView.format_error')
    def test_register_calls_format_error_on_invalid_data(self, mock_format_error):
        mock_format_error.return_value = Response({'errors': {}}, status=status.HTTP_400_BAD_REQUEST)
        
        request_data = {
            'nome': '',
            'sobrenome': 'Silva',
            'email': 'invalid',
            'senha': '123'
        }
        
        request = Mock()
        request.data = request_data
        
        UserController.register(request)
        
        mock_format_error.assert_called_once()

