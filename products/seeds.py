def seed_products():
    from products.models import Product
    products_data = [
        {
            'nome': 'Cupcake de Morango',
            'preco': 9.90,
            'imagem': 'https://www.canva.com/design/DAG46iJgFkQ/oLc4_D8ljJ7Wm61smLJy7g/view?utm_content=DAG46iJgFkQ&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h82c2989c51',
        },
        {
            'nome': 'Cupcake de Chocolate',
            'preco': 8.50,
            'imagem': 'https://www.canva.com/design/DAG46oWQEE4/kJprPrPK2QHxiFb-sfKf3Q/view?utm_content=DAG46oWQEE4&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h70f2ba7667',
        },
        {
            'nome': 'Cupcake de Baunilha',
            'preco': 7.99,
            'imagem': 'https://www.canva.com/design/DAG46oJZclo/2dVSLfulEF0kZNMmMAHWpg/view?utm_content=DAG46oJZclo&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h35a843c00c',
        },
        {
            'nome': 'Cupcake de Limão',
            'preco': 8.00,
            'imagem': 'https://www.canva.com/design/DAG46aaxefI/LHN_miBHKksf-vyRAJ8NUQ/view?utm_content=DAG46aaxefI&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=hfb4d1164d4',
        },
        {
            'nome': 'Cupcake de Frutas Vermelhas',
            'preco': 9.50,
            'imagem': 'https://www.canva.com/design/DAG46cbTEeo/d6mv8HaRyc0VXe8z8VuSGQ/view?utm_content=DAG46cbTEeo&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h0c46b54876',
        },
        {
            'nome': 'Cupcake de Banana',
            'preco': 8.30,
            'imagem': 'https://www.canva.com/design/DAG46WP9GQs/8iknjjjbBh_gpcS9eooHvg/view?utm_content=DAG46WP9GQs&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h726e013b77',
        },
        {
            'nome': 'Cupcake Red Velvet',
            'preco': 10.00,
            'imagem': 'https://www.canva.com/design/DAG46Yi87rU/QQ0ROyMxMPhXx8LS-1OhuA/view?utm_content=DAG46Yi87rU&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h3d13864134',
        },
        {
            'nome': 'Cupcake de Coco',
            'preco': 7.70,
            'imagem': 'https://www.canva.com/design/DAG46cTPahI/E2c4n9fF66nHKheATIxP4Q/view?utm_content=DAG46cTPahI&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=hdd9af5d682',
        },
        {
            'nome': 'Cupcake de Amendoim',
            'preco': 9.20,
            'imagem': 'https://www.canva.com/design/DAG46Vm5RLQ/RMh0QKQOV3UzqNr1F8ljkg/view?utm_content=DAG46Vm5RLQ&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=he3986d61c9',
        },
        {
            'nome': 'Cupcake de Caramelo Salgado',
            'preco': 10.50,
            'imagem': 'https://www.canva.com/design/DAG46Q7I-ps/18uVyLrm8tyUM9utgSHUgQ/view?utm_content=DAG46Q7I-ps&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h047b76a857',
        }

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
    import os
    import sys
    import django
    
    # Adicionar o diretório raiz ao path do Python
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, BASE_DIR)
    
    # Configurar o Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cupcake.settings')
    django.setup()
    
    # Agora pode executar a função
    seed_products()

