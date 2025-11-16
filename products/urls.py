from django.urls import path
from . import controller

urlpatterns = [
    path('', controller.list_products, name='list-products'),
    path('/', controller.list_products, name='list-products-slash'),
]

