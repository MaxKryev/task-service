# THIRDPARTY
from rest_framework import viewsets, filters, status
from rest_framework.response import Response

# FIRSTPARTY
from .models import Task
from .serializers import TaskSerializer
from .tasks import process_task


class TaskViewSet(viewsets.ModelViewSet):
    """View для управления задачами"""

    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'result']
    ordering_fields = ['created_at', 'updated_at', 'status']

    def get_queryset(self):
        """Фильтрация по статусу через query-параметр ?status=..."""
        queryset = super().get_queryset()
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param)
        return queryset

    def create(self, request, *args, **kwargs):
        """Переопределяем create, чтобы отправить задачу в очередь после создания."""
        response = super().create(request, *args, **kwargs)

        task_id = response.data['id']
        print(f"Задача {task_id} создана, отправлена в очередь...")

        # process_task(task_id)  # синхронная обработка задач
        process_task.delay(task_id)  # ассинхронная обработка задач

        return response
