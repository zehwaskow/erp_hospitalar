# Dockerfile do Flask
FROM python:3.10-slim

WORKDIR /app

RUN pip install poetry

COPY pyproject.toml poetry.lock* /app/

RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root

COPY . /app

# Roda o Flask na porta 5000 acessível externamente
CMD ["python", "app.py"]
