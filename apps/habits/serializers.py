from rest_framework import serializers

from .models import Habit


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = "__all__"
        read_only_fields = ["user"]

    def validate(self, data):
        # Нельзя одновременно выбирать связанную привычку и вознаграждение
        if data.get("related_habit") and data.get("reward"):
            raise serializers.ValidationError(
                "Нельзя одновременно указывать связанную привычку и вознаграждение"
            )

        # У приятной привычки не может быть вознаграждения или связанной привычки
        if data.get("is_pleasant") and (
            data.get("reward") or data.get("related_habit")
        ):
            raise serializers.ValidationError(
                "У приятной привычки не может быть вознаграждения или связанной привычки"
            )

        # Связанная привычка должна быть приятной
        if data.get("related_habit") and not data["related_habit"].is_pleasant:
            raise serializers.ValidationError("Связанная привычка должна быть приятной")

        return data
