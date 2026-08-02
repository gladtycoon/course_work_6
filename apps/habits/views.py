from rest_framework import generics, permissions, viewsets

from .models import Habit
from .serializers import HabitSerializer


class HabitViewSet(viewsets.ModelViewSet):
    """CRUD для привычек текущего пользователя."""

    serializer_class = HabitSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PublicHabitListAPIView(generics.ListAPIView):
    """Список публичных привычек (доступен всем)."""

    serializer_class = HabitSerializer
    permission_classes = [permissions.AllowAny]  # <-- ЭТО ГЛАВНОЕ!

    def get_queryset(self):
        return Habit.objects.filter(is_public=True)
