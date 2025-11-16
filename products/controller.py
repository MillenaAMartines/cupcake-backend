from rest_framework.decorators import api_view
from .models import Product
from .view import ProductView


class ProductController:
    def __init__(self, view=None):
        self.view = view or ProductView()
    
    def _list_logic(self):
        products = Product.objects.all()
        return self.view.format_list_success(products)
    
    def _details_logic(self, product_id):
        try:
            product = Product.objects.get(id=product_id)
            return self.view.format_details_success(product)
        except Product.DoesNotExist:
            return self.view.format_not_found()
    
    @staticmethod
    @api_view(['GET'])
    def list_products(request):
        controller = ProductController()
        return controller._list_logic()
    
    @staticmethod
    @api_view(['GET'])
    def details(request, id):
        controller = ProductController()
        return controller._details_logic(id)


def list_products(request):
    return ProductController.list_products(request)


def details(request, id):
    return ProductController.details(request, id)

