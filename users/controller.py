from rest_framework.decorators import api_view
from .serializers import UserRegistrationSerializer, generate_token
from .view import UserView


class UserController:
    @staticmethod
    @api_view(['POST'])
    def register(request):
        serializer = UserRegistrationSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            token = generate_token(user)
            return UserView.format_register_success(user, token)
        
        return UserView.format_error(serializer.errors)


def register(request):
    return UserController.register(request)
