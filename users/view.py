from rest_framework import status
from rest_framework.response import Response
from .serializers import UserResponseSerializer


class UserView:
    @staticmethod
    def format_register_success(user, token):
        user_data = UserResponseSerializer(user).data
        
        return Response({
            'user': user_data,
            'token': token,
            'message': 'Usuário cadastrado com sucesso'
        }, status=status.HTTP_201_CREATED)
    
    @staticmethod
    def format_error(errors, status_code=status.HTTP_400_BAD_REQUEST):
        return Response(errors, status=status_code)
