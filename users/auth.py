import jwt
from functools import wraps
from django.conf import settings
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth import get_user_model


User = get_user_model()


def _get_authorization_header(request):
    if hasattr(request, 'headers'):
        return request.headers.get('Authorization')
    return request.META.get('HTTP_AUTHORIZATION')


def jwt_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        auth_header = _get_authorization_header(request)

        if not auth_header:
            return Response(
                {'message': 'Token não fornecido'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return Response(
                {'message': 'Token inválido'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        token = parts[1]

        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            return Response(
                {'message': 'Token expirado'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        except jwt.InvalidTokenError:
            return Response(
                {'message': 'Token inválido'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        user_id = payload.get('user_id')

        if not user_id:
            return Response(
                {'message': 'Token inválido'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'message': 'Usuário não encontrado'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        request.jwt_payload = payload
        request.jwt_user = user

        return view_func(request, *args, **kwargs)

    return _wrapped


