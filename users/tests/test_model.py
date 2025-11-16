import pytest
from django.contrib.auth import get_user_model
from django.db import IntegrityError

User = get_user_model()


@pytest.mark.django_db
class TestUserManager:
    def test_create_user_success(self):
        user = User.objects.create_user(
            email='teste@e xample.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        assert user.email == 'teste@example.com'
        assert user.nome == 'João'
        assert user.sobrenome == 'Silva'
        assert user.check_password('senha123')
        assert user.id is not None
    
    def test_create_user_without_email_raises_error(self):
        with pytest.raises(ValueError, match='O email é obrigatório'):
            User.objects.create_user(
                email='',
                nome='João',
                sobrenome='Silva',
                password='senha123'
            )
    
    def test_create_user_normalizes_email(self):
        user = User.objects.create_user(
            email='TESTE@EXAMPLE.COM',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        assert user.email == 'TESTE@example.com'
    
    def test_create_user_without_password(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva'
        )
        
        assert user.email == 'teste@example.com'
        assert not user.has_usable_password()
    
    def test_create_user_with_extra_fields(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123',
            last_login=None
        )
        
        assert user.email == 'teste@example.com'
        assert user.last_login is None


@pytest.mark.django_db
class TestUser:
    def test_user_str_representation(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        assert str(user) == 'João Silva (teste@example.com)'
    
    def test_user_email_is_unique(self):
        User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        with pytest.raises(IntegrityError):
            User.objects.create_user(
                email='teste@example.com',
                nome='Maria',
                sobrenome='Santos',
                password='senha456'
            )
    
    def test_user_username_field_is_email(self):
        assert User.USERNAME_FIELD == 'email'
    
    def test_user_required_fields(self):
        assert 'nome' in User.REQUIRED_FIELDS
        assert 'sobrenome' in User.REQUIRED_FIELDS
    
    def test_user_meta_verbose_name(self):
        assert User._meta.verbose_name == 'Usuário'
        assert User._meta.verbose_name_plural == 'Usuários'
    
    def test_user_password_hashing(self):
        user = User.objects.create_user(
            email='teste@example.com',
            nome='João',
            sobrenome='Silva',
            password='senha123'
        )
        
        assert user.password != 'senha123'
        assert user.check_password('senha123')
        assert not user.check_password('senha_errada')

