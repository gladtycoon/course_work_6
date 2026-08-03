FROM python:3.12-slim

WORKDIR /app

# Устанавливаем системные зависимости для psycopg2
RUN apt-get update && apt-get install -y libpq-dev gcc && rm -rf /var/lib/apt/lists/*

# Устанавливаем Poetry
RUN pip install --no-cache-dir poetry==1.8.0

# Копируем только файлы с зависимостями (для кеширования)
COPY pyproject.toml poetry.lock ./

# Устанавливаем зависимости (без самого проекта)
RUN poetry config virtualenvs.create false && poetry install --no-interaction --no-ansi --no-root

# Копируем весь код
COPY . .

# Запускаем приложение
CMD ["poetry", "run", "python", "manage.py", "runserver", "0.0.0.0:8000"]