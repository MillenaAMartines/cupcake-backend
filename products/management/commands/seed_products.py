from django.core.management.base import BaseCommand
from products.seeds import seed_products


class Command(BaseCommand):
    help = 'Popula o banco de dados com produtos iniciais'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🌱 Iniciando seeds de produtos...'))
        seed_products()
        self.stdout.write(self.style.SUCCESS('✅ Seeds concluídos com sucesso!'))

