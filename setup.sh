#!/bin/bash

echo "🚀 Configurando projeto Django..."

# Verificar se Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Docker não está instalado. Instale primeiro: https://www.docker.com/"
    exit 1
fi

# Verificar se docker-compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo "❌ docker-compose não está instalado. Instale primeiro."
    exit 1
fi

# Subir banco de dados MySQL
echo "🐳 Subindo banco de dados MySQL com Docker..."
docker-compose up -d

# Aguardar MySQL ficar pronto
echo "⏳ Aguardando MySQL ficar pronto..."
for i in {1..30}; do
    if docker-compose exec -T db mysqladmin ping -h localhost --silent 2>/dev/null; then
        echo "✅ MySQL está pronto"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "⚠️  MySQL ainda não está pronto, mas continuando..."
    else
        sleep 1
    fi
done

# Verificar se pyenv está instalado
if ! command -v pyenv &> /dev/null; then
    echo "❌ pyenv não está instalado. Instale primeiro: https://github.com/pyenv/pyenv"
    exit 1
fi

# Configurar Python
echo "📦 Configurando Python com pyenv..."

# Verificar se Python 3.11.0 já está instalado
if pyenv versions --bare | grep -q "^3.11.0$"; then
    echo "✅ Python 3.11.0 já está instalado"
else
    echo "⏳ Instalando Python 3.11.0 (isso pode demorar alguns minutos)..."
    echo "   Se travar aqui, você pode:"
    echo "   1. Cancelar (Ctrl+C)"
    echo "   2. Instalar manualmente: pyenv install 3.11.0"
    echo "   3. Rodar o script novamente"
    pyenv install 3.11.0 || {
        echo "⚠️  Instalação do Python falhou ou foi cancelada"
        echo "   Você pode instalar manualmente depois com: pyenv install 3.11.0"
        echo "   Continuando com a versão atual do Python..."
    }
fi

# Definir versão local (se disponível)
if pyenv versions --bare | grep -q "^3.11.0$"; then
    pyenv local 3.11.0
    echo "✅ Python 3.11.0 configurado"
else
    echo "⚠️  Usando versão atual do Python: $(python --version)"
fi

# Criar ambiente virtual
echo "🔧 Criando ambiente virtual..."
if [ ! -d "venv" ]; then
    python -m venv venv
    echo "✅ Ambiente virtual criado"
else
    echo "✅ Ambiente virtual já existe"
fi

# Ativar ambiente virtual
echo "🔌 Ativando ambiente virtual..."
source venv/bin/activate

# Criar arquivo .env se não existir
if [ ! -f .env ]; then
    echo "📝 Criando arquivo .env..."
    cp env.example .env
fi

# Instalar dependências
echo "📥 Instalando dependências..."
pip install --upgrade pip
echo "   Instalando pacotes (isso pode demorar alguns minutos)..."
pip install -r requirements.txt || {
    echo "⚠️  Algumas dependências falharam, tentando novamente..."
    pip install Django djangorestframework django-cors-headers PyJWT pymysql python-dotenv cryptography
}

# Criar migrações
echo "🗄️  Criando migrações..."
python manage.py makemigrations

# Aplicar migrações
echo "📊 Aplicando migrações..."
python manage.py migrate

echo ""
echo "✅ Setup concluído!"
echo ""
echo "Para rodar o servidor:"
echo "  1. source venv/bin/activate"
echo "  2. python manage.py runserver"
echo ""
echo "O MySQL está rodando em: localhost:3306"
echo "Para parar o MySQL: docker-compose down"
echo ""

