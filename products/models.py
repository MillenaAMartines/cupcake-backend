from django.db import models


class Product(models.Model):
    nome = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.URLField(max_length=500)
    
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['id']
    
    def __str__(self):
        return self.nome

