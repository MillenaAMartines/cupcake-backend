from django.urls import path
from . import controller

urlpatterns = [
    path('<int:id>/details', controller.details, name='product-details'),
    path('<int:id>/details/', controller.details, name='product-details-slash'),
    path('', controller.list_products, name='list-products'),
    path('/', controller.list_products, name='list-products-slash'),
]

