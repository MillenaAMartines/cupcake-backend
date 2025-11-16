from rest_framework.decorators import api_view
from .serializers import UserRegistrationSerializer, generate_token
from .view import UserView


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
    
    @staticmethod
    @api_view(['POST'])
    def register(request):
        controller = UserController()
        return controller._register_logic(request.data)


def register(request):
    return UserController.register(request)
