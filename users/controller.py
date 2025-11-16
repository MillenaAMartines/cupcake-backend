from rest_framework.decorators import api_view
from django.contrib.auth import get_user_model
from .serializers import UserRegistrationSerializer, UserLoginSerializer, generate_token
from .view import UserView

User = get_user_model()


class UserController:
    def __init__(self, serializer_class=None, view=None, token_generator=None):
        self.serializer_class = serializer_class or UserRegistrationSerializer
        self.view = view or UserView
        self.token_generator = token_generator or generate_token
    
    def _register_logic(self, request_data):
        serializer = self.serializer_class(data=request_data)
        
        if serializer.is_valid():
            user = serializer.save()
            token = self.token_generator(user)
            return self.view.format_register_success(user, token)
        
        return self.view.format_error(serializer.errors)
    
    def _login_logic(self, request_data):
        serializer = UserLoginSerializer(data=request_data)
        
        if not serializer.is_valid():
            return self.view.format_error(serializer.errors)
        
        email = serializer.validated_data['email']
        senha = serializer.validated_data['senha']
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return self.view.format_login_error()
        
        if not user.check_password(senha):
            return self.view.format_login_error()
        
        token = self.token_generator(user)
        return self.view.format_login_success(user, token)
    
    @staticmethod
    @api_view(['POST'])
    def register(request):
        controller = UserController()
        return controller._register_logic(request.data)
    
    @staticmethod
    @api_view(['POST'])
    def login(request):
        controller = UserController()
        return controller._login_logic(request.data)


def register(request):
    return UserController.register(request)


def login(request):
    return UserController.login(request)
