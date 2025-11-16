"""
Configuração do pytest para o projeto Django.
Garante que o pytest-django seja carregado corretamente.
"""
import os
import pytest

# Garante que o pytest-django está disponível
pytest_plugins = ['pytest_django']

# Configura variável de ambiente para indicar que estamos em modo de teste
# Isso ajuda o settings.py a detectar que deve usar SQLite em memória
os.environ['USE_TEST_DB'] = 'True'

