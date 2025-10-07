# Email Service Boilerplate

Este é um boilerplate para criação de microserviços de envio de email usando FastAPI, seguindo uma arquitetura limpa e organizada.

## Estrutura do Projeto

```
fastapi-boilerplate/
├── app/
│   ├── __init__.py
│   ├── main.py             # Aplicação FastAPI principal
│   ├── api.py              # Configuração das rotas da API
│   ├── settings.py         # Configurações da aplicação
│   ├── providers/
│   │   ├── __init__.py
│   │   └── email_client.py # Provider para envio de emails via SMTP
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── email.py        # Schemas Pydantic para request/response
│   ├── services/
│   │   ├── __init__.py
│   │   ├── interfaces.py   # Interfaces abstratas dos serviços
│   │   └── email.py        # Implementação do serviço de email
│   └── routers/
│       ├── __init__.py
│       └── email.py        # Router FastAPI para endpoints de email
├── Dockerfile              # Configuração do container Docker
├── docker-compose.yml      # Configuração do Docker Compose
├── pyproject.toml          # Configuração do projeto e dependências (UV)
├── requirements.txt        # Dependências (compatibilidade)
├── .env.example            # Exemplo de variáveis de ambiente
└── README.md               # Este arquivo
```

## Funcionalidades

- ✅ Envio de emails via SMTP
- ✅ Suporte a HTML e texto plano
- ✅ CC e BCC
- ✅ Validação de emails
- ✅ Tratamento de erros
- ✅ Documentação automática (Swagger/OpenAPI)
- ✅ Arquitetura limpa com separação de responsabilidades
- ✅ Injeção de dependências
- ✅ Configuração via variáveis de ambiente
- ✅ Gerenciamento de dependências com UV
- ✅ Containerização com Docker
- ✅ Deploy simplificado com Docker Compose

## Configuração

1. Copie o arquivo `env.example` para `.env`:

```bash
cp env.example .env
```

2. Configure as variáveis de ambiente no arquivo `.env`:

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_USE_TLS=true
PORT=5006
```

## Como Usar

### Pré-requisitos

- Python 3.13+
- [UV](https://docs.astral.sh/uv/) para gerenciamento de dependências

### Instalação das Dependências

Este projeto utiliza o UV para gerenciamento de dependências. Para instalar as dependências:

```bash
# Instalar o UV (se ainda não tiver instalado)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Instalar as dependências do projeto
uv sync
```

### Executar a Aplicação

#### Desenvolvimento Local

```bash
# Usando UV
uv run uvicorn app.main:app --reload --port 5006

# Ou ativando o ambiente virtual
source .venv/bin/activate
uvicorn app.main:app --reload --port 5006
```

#### Usando Docker

```bash
# Build da imagem
docker build -t fastapi-boilerplate .

# Executar o container
docker run -p 5006:5006 --env-file .env fastapi-boilerplate
```

#### Usando Docker Compose

```bash
# Executar com docker-compose
docker-compose up --build

# Executar em background
docker-compose up -d --build
```

### Endpoints Disponíveis

- `GET /ping` - Health check simples
- `GET /health` - Health check detalhado
- `POST /api/email/send` - Enviar email

### Exemplo de Uso da API

```bash
curl -X POST "http://localhost:5006/api/email/send" \
     -H "Content-Type: application/json" \
     -d '{
       "to_email": "user@example.com",
       "subject": "Teste de Email",
       "body": "Este é um email de teste!",
       "is_html": false
     }'
```

### Documentação da API

Acesse `http://localhost:5006/docs` para ver a documentação interativa da API.

## Arquitetura

Este boilerplate segue os princípios de Clean Architecture:

- **Providers**: Camada de infraestrutura (SMTP, banco de dados, etc.)
- **Services**: Camada de aplicação (lógica de negócio)
- **Routers**: Camada de apresentação (endpoints HTTP)
- **Schemas**: Modelos de dados (Pydantic)
- **Interfaces**: Contratos abstratos para injeção de dependências

## Docker Compose

Para facilitar o deploy e desenvolvimento, o projeto inclui um arquivo `docker-compose.yml` que permite executar a aplicação de forma containerizada:

### Configuração do Docker Compose

O arquivo `docker-compose.yml` configura:

- **Serviço da aplicação**: Container com a aplicação FastAPI
- **Porta exposta**: 5006 (configurável via variável de ambiente)
- **Variáveis de ambiente**: Carregadas automaticamente do arquivo `.env`
- **Volumes**: Para desenvolvimento com hot-reload (opcional)

### Comandos Úteis

```bash
# Iniciar os serviços
docker-compose up

# Iniciar em background
docker-compose up -d

# Rebuild e iniciar
docker-compose up --build

# Parar os serviços
docker-compose down

# Ver logs
docker-compose logs -f

# Executar comandos no container
docker-compose exec app bash
```

### Variáveis de Ambiente para Docker

Certifique-se de que o arquivo `.env` está configurado corretamente:

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_USE_TLS=true
PORT=5006
```

## Gerenciamento de Dependências com UV

Este projeto utiliza o [UV](https://docs.astral.sh/uv/) como gerenciador de dependências, que oferece:

- ⚡ **Velocidade**: Até 10-100x mais rápido que pip
- 🔒 **Reproduzibilidade**: Lock files automáticos
- 🐍 **Compatibilidade**: Funciona com projetos pip existentes
- 📦 **Gestão de ambientes**: Criação e ativação automática de ambientes virtuais

### Comandos UV Úteis

```bash
# Instalar dependências
uv sync

# Adicionar nova dependência
uv add fastapi

# Adicionar dependência de desenvolvimento
uv add --dev pytest

# Remover dependência
uv remove package-name

# Atualizar dependências
uv sync --upgrade

# Executar comando no ambiente virtual
uv run python script.py

# Ativar ambiente virtual manualmente
source .venv/bin/activate
```

### Vantagens do UV

- **Instalação rápida**: Dependências são instaladas em segundos
- **Lock files**: Garante builds reproduzíveis
- **Compatibilidade**: Funciona com `requirements.txt` existente
- **Integração Docker**: Otimizado para containers

## Personalização

Para adaptar este boilerplate para suas necessidades:

1. Modifique os schemas em `schemas/email.py` conforme necessário
2. Ajuste a lógica de negócio em `services/email.py`
3. Adicione novos providers em `providers/`
4. Crie novos routers em `routers/`
5. Atualize as configurações em `settings.py`

## Exemplo de Configuração para Gmail

Para usar com Gmail, você precisará:

1. Ativar a verificação em 2 etapas na sua conta Google
2. Gerar uma senha de aplicativo
3. Usar essa senha no campo `SMTP_PASSWORD`

```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=seu-email@gmail.com
SMTP_PASSWORD=sua-senha-de-aplicativo
SMTP_USE_TLS=true
```
