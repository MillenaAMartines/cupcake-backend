from unittest.mock import Mock, patch
from rest_framework import status
from rest_framework.response import Response
from users.controller import UserController


class TestUserController:
    def test_register_success(self):
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        mock_user = Mock()
        mock_user.id = 1
        mock_user.nome = 'João'
        mock_user.sobrenome = 'Silva'
        mock_user.email = 'joao@example.com'
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.save.return_value = mock_user
        
        mock_serializer_class = Mock(return_value=mock_serializer)
        mock_token_generator = Mock(return_value='mocked_jwt_token_12345')
        
        mock_view = Mock()
        expected_response = Response({
            'user': {'id': 1, 'nome': 'João', 'sobrenome': 'Silva', 'email': 'joao@example.com'},
            'token': 'mocked_jwt_token_12345',
            'message': 'Usuário cadastrado com sucesso'
        }, status=status.HTTP_201_CREATED)
        mock_view.format_register_success.return_value = expected_response
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        response = controller._register_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_serializer.save.assert_called_once()
        mock_token_generator.assert_called_once_with(mock_user)
        mock_view.format_register_success.assert_called_once_with(mock_user, 'mocked_jwt_token_12345')
    
    def test_register_invalid_data(self):
        request_data = {
            'nome': '',
            'sobrenome': 'Silva',
            'email': 'invalid-email',
            'senha': '123'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {
            'nome': ['Este campo não pode estar vazio.'],
            'email': ['Insira um endereço de email válido.'],
            'senha': ['Certifique-se de que este campo tenha pelo menos 6 caracteres.']
        }
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_view = Mock()
        expected_response = Response(mock_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        mock_view.format_error.return_value = expected_response
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view
        )
        
        response = controller._register_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_serializer.save.assert_not_called()
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
    
    def test_register_duplicate_email(self):
        request_data = {
            'nome': 'Maria',
            'sobrenome': 'Santos',
            'email': 'existente@example.com',
            'senha': 'senha456'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {
            'email': ['Este email já está cadastrado.']
        }
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_view = Mock()
        expected_response = Response(mock_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        mock_view.format_error.return_value = expected_response
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view
        )
        
        response = controller._register_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_serializer.save.assert_not_called()
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
    
    def test_register_short_password(self):
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': '12345'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {
            'senha': ['Certifique-se de que este campo tenha pelo menos 6 caracteres.']
        }
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_view = Mock()
        expected_response = Response(mock_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        mock_view.format_error.return_value = expected_response
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view
        )
        
        response = controller._register_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_serializer.save.assert_not_called()
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
    
    def test_register_missing_fields(self):
        request_data = {
            'nome': 'João',
            'email': 'joao@example.com'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {
            'sobrenome': ['Este campo é obrigatório.'],
            'senha': ['Este campo é obrigatório.']
        }
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_view = Mock()
        expected_response = Response(mock_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        mock_view.format_error.return_value = expected_response
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view
        )
        
        response = controller._register_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_serializer.save.assert_not_called()
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
    
    def test_register_calls_generate_token(self):
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        mock_user = Mock()
        mock_user.id = 1
        mock_user.email = 'joao@example.com'
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.save.return_value = mock_user
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_token_generator = Mock(return_value='mocked_token')
        mock_view = Mock()
        mock_view.format_register_success.return_value = Response({'success': True}, status=status.HTTP_201_CREATED)
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        controller._register_logic(request_data)
        
        mock_token_generator.assert_called_once_with(mock_user)
        mock_view.format_register_success.assert_called_once_with(mock_user, 'mocked_token')
    
    def test_register_calls_format_error_on_invalid_data(self):
        request_data = {
            'nome': '',
            'sobrenome': 'Silva',
            'email': 'invalid',
            'senha': '123'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {'nome': ['Este campo não pode estar vazio.']}
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_view = Mock()
        mock_view.format_error.return_value = Response({'errors': {}}, status=status.HTTP_400_BAD_REQUEST)
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view
        )
        
        controller._register_logic(request_data)
        
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
        mock_serializer.save.assert_not_called()
    
    def test_register_serializer_receives_correct_data(self):
        request_data = {
            'nome': 'Maria',
            'sobrenome': 'Santos',
            'email': 'maria@example.com',
            'senha': 'senha_segura_123'
        }
        
        mock_user = Mock()
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.save.return_value = mock_user
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_token_generator = Mock(return_value='token')
        mock_view = Mock()
        mock_view.format_register_success.return_value = Response({}, status=status.HTTP_201_CREATED)
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        controller._register_logic(request_data)
        
        mock_serializer_class.assert_called_once_with(data=request_data)
    
    def test_register_does_not_call_save_when_invalid(self):
        request_data = {
            'nome': 'João',
            'sobrenome': 'Silva',
            'email': 'joao@example.com',
            'senha': '123'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {'senha': ['Senha muito curta']}
        mock_serializer_class = Mock(return_value=mock_serializer)
        
        mock_token_generator = Mock()
        mock_view = Mock()
        
        controller = UserController(
            serializer_class=mock_serializer_class,
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        controller._register_logic(request_data)
        
        mock_serializer.save.assert_not_called()
        mock_token_generator.assert_not_called()
        mock_view.format_register_success.assert_not_called()
    
    @patch('users.controller.UserLoginSerializer')
    @patch('users.controller.User')
    def test_login_success(self, mock_user_model, mock_serializer_class):
        request_data = {
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        mock_user = Mock()
        mock_user.id = 1
        mock_user.nome = 'João'
        mock_user.sobrenome = 'Silva'
        mock_user.email = 'joao@example.com'
        mock_user.check_password.return_value = True
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.validated_data = {
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        mock_serializer_class.return_value = mock_serializer
        
        mock_user_model.objects.get.return_value = mock_user
        
        mock_token_generator = Mock(return_value='mocked_jwt_token_12345')
        
        mock_view = Mock()
        expected_response = Response({
            'user': {'id': 1, 'nome': 'João', 'sobrenome': 'Silva', 'email': 'joao@example.com'},
            'token': 'mocked_jwt_token_12345',
            'message': 'Login realizado com sucesso'
        }, status=200)
        mock_view.format_login_success.return_value = expected_response
        
        controller = UserController(
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        response = controller._login_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_user_model.objects.get.assert_called_once_with(email='joao@example.com')
        mock_user.check_password.assert_called_once_with('senha123')
        mock_token_generator.assert_called_once_with(mock_user)
        mock_view.format_login_success.assert_called_once_with(mock_user, 'mocked_jwt_token_12345')
    
    @patch('users.controller.UserLoginSerializer')
    def test_login_invalid_email(self, mock_serializer_class):
        request_data = {
            'email': 'invalid-email',
            'senha': 'senha123'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {
            'email': ['Insira um endereço de email válido.']
        }
        mock_serializer_class.return_value = mock_serializer
        
        mock_view = Mock()
        expected_response = Response(mock_serializer.errors, status=400)
        mock_view.format_error.return_value = expected_response
        
        controller = UserController(view=mock_view)
        
        response = controller._login_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
    
    @patch('users.controller.UserLoginSerializer')
    def test_login_missing_fields(self, mock_serializer_class):
        request_data = {
            'email': 'joao@example.com'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = False
        mock_serializer.errors = {
            'senha': ['Este campo é obrigatório.']
        }
        mock_serializer_class.return_value = mock_serializer
        
        mock_view = Mock()
        expected_response = Response(mock_serializer.errors, status=400)
        mock_view.format_error.return_value = expected_response
        
        controller = UserController(view=mock_view)
        
        response = controller._login_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_view.format_error.assert_called_once_with(mock_serializer.errors)
    
    @patch('users.controller.UserLoginSerializer')
    @patch('users.controller.User')
    def test_login_user_not_found(self, mock_user_model, mock_serializer_class):
        request_data = {
            'email': 'naoexiste@example.com',
            'senha': 'senha123'
        }
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.validated_data = {
            'email': 'naoexiste@example.com',
            'senha': 'senha123'
        }
        mock_serializer_class.return_value = mock_serializer
        
        # Criar uma exceção DoesNotExist
        class DoesNotExist(Exception):
            pass
        
        mock_user_model.DoesNotExist = DoesNotExist
        mock_user_model.objects.get.side_effect = DoesNotExist()
        
        mock_view = Mock()
        expected_response = Response(
            {'message': 'Credenciais inválidas'}, 
            status=401
        )
        mock_view.format_login_error.return_value = expected_response
        
        controller = UserController(view=mock_view)
        
        response = controller._login_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_user_model.objects.get.assert_called_once_with(email='naoexiste@example.com')
        mock_view.format_login_error.assert_called_once()
    
    @patch('users.controller.UserLoginSerializer')
    @patch('users.controller.User')
    def test_login_wrong_password(self, mock_user_model, mock_serializer_class):
        request_data = {
            'email': 'joao@example.com',
            'senha': 'senha_errada'
        }
        
        mock_user = Mock()
        mock_user.id = 1
        mock_user.email = 'joao@example.com'
        mock_user.check_password.return_value = False
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.validated_data = {
            'email': 'joao@example.com',
            'senha': 'senha_errada'
        }
        mock_serializer_class.return_value = mock_serializer
        
        mock_user_model.objects.get.return_value = mock_user
        
        mock_view = Mock()
        expected_response = Response(
            {'message': 'Credenciais inválidas'}, 
            status=401
        )
        mock_view.format_login_error.return_value = expected_response
        
        controller = UserController(view=mock_view)
        
        response = controller._login_logic(request_data)
        
        assert response == expected_response
        mock_serializer_class.assert_called_once_with(data=request_data)
        mock_serializer.is_valid.assert_called_once()
        mock_user_model.objects.get.assert_called_once_with(email='joao@example.com')
        mock_user.check_password.assert_called_once_with('senha_errada')
        mock_view.format_login_error.assert_called_once()
    
    @patch('users.controller.UserLoginSerializer')
    @patch('users.controller.User')
    def test_login_calls_generate_token_on_success(self, mock_user_model, mock_serializer_class):
        request_data = {
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        
        mock_user = Mock()
        mock_user.id = 1
        mock_user.email = 'joao@example.com'
        mock_user.check_password.return_value = True
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.validated_data = {
            'email': 'joao@example.com',
            'senha': 'senha123'
        }
        mock_serializer_class.return_value = mock_serializer
        
        mock_user_model.objects.get.return_value = mock_user
        
        mock_token_generator = Mock(return_value='mocked_token')
        mock_view = Mock()
        mock_view.format_login_success.return_value = Response({'success': True}, status=200)
        
        controller = UserController(
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        controller._login_logic(request_data)
        
        mock_token_generator.assert_called_once_with(mock_user)
        mock_view.format_login_success.assert_called_once_with(mock_user, 'mocked_token')
    
    @patch('users.controller.UserLoginSerializer')
    @patch('users.controller.User')
    def test_login_does_not_call_token_generator_on_error(self, mock_user_model, mock_serializer_class):
        request_data = {
            'email': 'joao@example.com',
            'senha': 'senha_errada'
        }
        
        mock_user = Mock()
        mock_user.check_password.return_value = False
        
        mock_serializer = Mock()
        mock_serializer.is_valid.return_value = True
        mock_serializer.validated_data = {
            'email': 'joao@example.com',
            'senha': 'senha_errada'
        }
        mock_serializer_class.return_value = mock_serializer
        
        mock_user_model.objects.get.return_value = mock_user
        
        mock_token_generator = Mock()
        mock_view = Mock()
        mock_view.format_login_error.return_value = Response({'message': 'Credenciais inválidas'}, status=401)
        
        controller = UserController(
            view=mock_view,
            token_generator=mock_token_generator
        )
        
        controller._login_logic(request_data)
        
        mock_token_generator.assert_not_called()
        mock_view.format_login_success.assert_not_called()

