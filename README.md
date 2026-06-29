# API de Biometria
API para cadastro de usuários e validação de identidade biométrica.

## Tecnologias
- Python 3.10
- FastAPI
- SQLite
- SQLAlchemy
- Docker

## Endpoints
- `POST /users` — Criar usuário
- `GET /users` — Listar usuários
- `GET /users/{id}` — Buscar usuário por id
- `POST /users/{id}/validate` — Validar biometria

## Regras de negócio
- `document` deve ser único
- `name` é obrigatório
- 404 para usuário não encontrado
- não permite validação mais de uma vez

## Como executar

Para executar o projeto e subir a imagem, rode:
    docker-compose up --build

A documentação Swagger estará disponível em:
    http://localhost:8000/docs

Para executar testes localmente:
    python -m pytest --cov=app --cov-report=html app/tests

A cobertura é gerada na pasta `htmlcov/`.
