from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import HabitViewSet, PublicHabitListAPIView

router = DefaultRouter()
router.register(r"habits", HabitViewSet, basename="habit")

urlpatterns = [
    path("", include(router.urls)),  # /api/habits/
    path(
        "public/", PublicHabitListAPIView.as_view(), name="public-habits"
    ),  # /api/habits/public/
]
