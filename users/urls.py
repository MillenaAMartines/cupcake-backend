from django.urls import path
from . import controller

urlpatterns = [
    path('register/', controller.register, name='register'),
    path('register', controller.register, name='register-no-slash'),
    path('login/', controller.login, name='login'),
    path('login', controller.login, name='login-no-slash'),
]
