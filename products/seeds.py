from products.models import Product


def seed_products():
    products_data = [
        {
            'nome': 'Cupcake de Morango',
            'preco': 9.90,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Chocolate',
            'preco': 8.50,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Baunilha',
            'preco': 7.99,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Limão',
            'preco': 8.00,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Mirtilo',
            'preco': 9.50,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Coco',
            'preco': 8.30,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake Red Velvet',
            'preco': 10.00,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Cenoura',
            'preco': 7.70,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Amendoim',
            'preco': 9.20,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
        {
            'nome': 'Cupcake de Caramelo Salgado',
            'preco': 10.50,
            'imagem': 'https://thumbs.dreamstime.com/b/ilustra%C3%A7%C3%A3o-de-cupcake-belo-desenho-animado-baunilha-e-cereja-do-vetor-esbo%C3%A7ada-266042392.jpg?w=768',
        },
    ]
    
    created_count = 0
    updated_count = 0
    
    for product_data in products_data:
        product, created = Product.objects.get_or_create(
            nome=product_data['nome'],
            defaults={
                'preco': product_data['preco'],
                'imagem': product_data['imagem'],
            }
        )
        
        if created:
            created_count += 1
            print(f"✅ Criado: {product.nome}")
        else:
            product.preco = product_data['preco']
            product.imagem = product_data['imagem']
            product.save()
            updated_count += 1
            print(f"🔄 Atualizado: {product.nome}")
    
    print(f"\n📊 Resumo: {created_count} produtos criados, {updated_count} produtos atualizados")
    print(f"📦 Total de produtos no banco: {Product.objects.count()}")


if __name__ == '__main__':
    seed_products()

