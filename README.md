# 🧠 Трекер полезных привычек

Бэкенд-часть SPA-приложения для трекинга привычек, вдохновленная книгой Джеймса Клира «Атомные привычки».

## 📌 Актуальные адреса

- **Сайт (API):** [http://84.252.136.249/api/](http://84.252.136.249/api/)
- **Документация Swagger:** [http://84.252.136.249/swagger/](http://84.252.136.249/swagger/)
- **Админка Django:** [http://84.252.136.249/admin/](http://84.252.136.249/admin/)

---

## 🛠 Технологии

- Python 3.12
- Django 6.0
- Django REST Framework 3.17
- PostgreSQL 16
- Redis 8.0
- Celery 5.6
- Nginx
- Docker & Docker Compose
- Poetry

---
## 🐳 Запуск через Docker (локально)

Убедитесь, что Docker и Docker Compose установлены.

Запустите проект:
docker compose up --build

После сборки проект будет доступен по адресу: http://localhost

Или через IP: docker compose up -d

## 🔄 CI/CD (GitHub Actions)

При пуше в ветку feature_cw6 автоматически запускается пайплайн:

Тесты — проверка работоспособности Django-проекта.

Сборка Docker-образов — проверка, что образы собираются без ошибок.

Деплой — автоматическое развертывание проекта на удаленном сервере по SSH (адрес: 84.252.136.249).

Для деплоя в GitHub Actions используются секреты: SERVER_IP, SERVER_USER, SERVER_SSH_KEY.

## 🚀 Локальный запуск (без Docker)

1. **Клонировать репозиторий:**
   ```bash
   git clone https://github.com/gladtycoon/course_work_6.git
   cd course_work_6
   
📌 Автор
Ivan Sokolskiy
📧 gladtycoon@gmail.com
📅 2026