# THIRDPARTY
from rest_framework import serializers

# FIRSTPARTY
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Task"""

    class Meta:
        model = Task
        fields = ['id', 'title', 'status', 'result', 'created_at', 'updated_at']
        read_only_fields = ['status', 'result', 'created_at', 'updated_at']

    def create(self, validated_data):
        """При создании задачи статус всегда new"""
        validated_data['status'] = Task.STATUS_NEW
        return super().create(validated_data)
