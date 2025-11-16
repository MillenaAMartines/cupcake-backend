from django.urls import path, include

urlpatterns = [
    path('auth/', include('users.urls')),
    path('products', include('products.urls')),
    path('products/', include('products.urls')),
    path('order', include('orders.urls')),
    path('order/', include('orders.urls')),
]
