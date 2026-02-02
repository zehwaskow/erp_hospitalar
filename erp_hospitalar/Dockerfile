# Dockerfile do Django
FROM python:3.10-slim

# Instala ferramentas do sistema necessárias para o Postgres
RUN apt-get update && apt-get install -y libpq-dev gcc

WORKDIR /app

# Instala o Poetry
RUN pip install poetry

# Copia os arquivos de configuração
COPY pyproject.toml poetry.lock* /app/

# Instala as dependências (sem criar virtualenv, pois o container já é isolado)
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root

# Copia o código do projeto
COPY . /app

# Comando para rodar o servidor
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
