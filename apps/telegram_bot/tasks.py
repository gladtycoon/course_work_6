import requests
from celery import shared_task
from django.conf import settings

from apps.habits.models import Habit


@shared_task
def send_habit_reminder():
    bot_token = settings.TELEGRAM_BOT_TOKEN
    habits = Habit.objects.all()
    for habit in habits:
        # Здесь логика отправки (для примера — просто вывод в консоль)
        print(f"Напоминание: {habit.action} в {habit.time} в {habit.place}")
        # Реальный запрос к ТГ (раскомментировать, когда будет токен)
        # url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        # requests.post(url, data={"chat_id": chat_id, "text": f"Напоминание: {habit.action}"})
