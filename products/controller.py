from rest_framework.decorators import api_view
from .models import Product
from .view import ProductView


class ProductController:
    def __init__(self, view=None):
        self.view = view or ProductView()
    
    def _list_logic(self):
        products = Product.objects.all()
        return self.view.format_list_success(products)
    
    @staticmethod
    @api_view(['GET'])
    def list_products(request):
        controller = ProductController()
        return controller._list_logic()


def list_products(request):
    return ProductController.list_products(request)

