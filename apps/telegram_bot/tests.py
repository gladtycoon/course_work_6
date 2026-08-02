from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient

from .models import Habit


class HabitTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.username = settings.TEST_USERNAME
        self.password = settings.TEST_USER_PASSWORD
        self.user = User.objects.create_user(
            username=self.username, password=self.password
        )
        self.client.force_authenticate(user=self.user)

    def test_create_habit(self):
        """Тестируем создание привычки."""
        data = {
            "place": "Дом",
            "time": "08:00:00",
            "action": "Зарядка",
            "is_pleasant": False,
            "duration": 60,
            "is_public": True,
        }
        response = self.client.post("/api/habits/", data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Habit.objects.count(), 1)
