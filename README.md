# Backend Cupcake - Django MVC

Projeto Django com arquitetura MVC para API de autenticação.

## Pré-requisitos

- Python 3.8+
- pyenv instalado
- pip

## Instalação

### 1. Configurar Python com pyenv

```bash
# Instalar Python (se ainda não tiver)
pyenv install 3.11.0

# Definir versão local do projeto
pyenv local 3.11.0
```

### 2. Criar ambiente virtual

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# No macOS/Linux:
source venv/bin/activate
# No Windows:
# venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar banco de dados

```bash
# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate
```

### 5. Criar superusuário (opcional)

```bash
python manage.py createsuperuser
```

### 6. Executar servidor

```bash
python manage.py runserver
```

O servidor estará disponível em `http://127.0.0.1:8000/`

## Endpoints

### POST /auth/register

Registra um novo usuário.

**Request:**
```json
{
    "nome": "João",
    "sobrenome": "da Silva",
    "email": "joao@gmail.com",
    "senha": "123456"
}
```

**Response (201 Created):**
```json
{
    "user": {
        "id": 1,
        "nome": "João",
        "sobrenome": "da Silva",
        "email": "joao@gmail.com"
    },
    "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "message": "Usuário cadastrado com sucesso"
}
```

**Response (400 Bad Request):**
```json
{
    "email": ["Este email já está cadastrado."]
}
```

## Estrutura do Projeto

```
backend-cupcake/
├── cupcake/              # Configurações do projeto Django
│   ├── __init__.py
│   ├── settings.py       # Configurações principais
│   ├── urls.py          # URLs principais
│   ├── wsgi.py
│   └── asgi.py
├── users/                # App de usuários (MVC)
│   ├── __init__.py
│   ├── model.py         # Modelo User (Model)
│   ├── controller.py    # Controllers (lógica de negócio)
│   ├── view.py          # Views (templates, se necessário)
│   ├── serializers.py   # Serializers para API
│   ├── urls.py          # URLs da app
│   └── admin.py        # Configuração do admin
├── manage.py
├── requirements.txt
└── README.md
```

## Tecnologias

- Django 4.2.7
- Django REST Framework 3.14.0
- PyJWT 2.8.0
- django-cors-headers 4.3.1

