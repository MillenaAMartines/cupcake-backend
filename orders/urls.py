from django.urls import path
from . import controller

urlpatterns = [
    path('', controller.create_order, name='create-order'),
    path('/', controller.create_order, name='create-order-slash'),
]

