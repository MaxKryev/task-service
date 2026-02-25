# STDLIB
import pytest

# THIRDPARTY
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from tasks_app.models import Task
from tasks_app.tasks import process_task


@pytest.mark.django_db
class TaskAPITestCase(APITestCase):
    """Тесты для API задач"""

    def test_create_task(self):
        """Тест создания задачи: POST /api/tasks/"""
        url = reverse('task-list')
        data = {'title': 'Создание задачи'}

        response = self.client.post(url, data, format='json')

        assert response.status_code == status.HTTP_201_CREATED
        assert Task.objects.count() == 1

        task = Task.objects.get()
        assert task.title == 'Создание задачи'
        assert task.status == Task.STATUS_NEW
        assert task.result is None

    def test_list_tasks_with_pagination(self):
        """Тест пагинации списка задач"""

        for i in range(15):
            Task.objects.create(title=f'Task {i}')

        url = reverse('task-list')
        response = self.client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 5
        assert response.data['count'] == 15
        assert response.data['next'] is not None

    def test_filter_by_status(self):
        """Тест фильтрации: GET /api/tasks/?status=..."""
        Task.objects.create(title='New task', status='new')
        Task.objects.create(title='Done task', status='done')
        Task.objects.create(title='Another new', status='new')

        url = reverse('task-list')
        response = self.client.get(f'{url}?status=new')

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 2
        assert all(task['status'] == 'new' for task in response.data['results'])

    def test_get_single_task(self):
        """Тест получения одной задачи: GET /api/tasks/{id}/"""
        task = Task.objects.create(title='Single task', status='done', result='success')

        url = reverse('task-detail', kwargs={'pk': task.id})
        response = self.client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['title'] == 'Single task'
        assert response.data['status'] == 'done'
        assert response.data['result'] == 'success'


@pytest.mark.django_db
class TaskProcessingTestCase(APITestCase):
    """Тесты бизнес-логики обработки задач."""

    def test_process_task_even_title(self):
        """Чётная длина title → status=done, result=success"""
        task = Task.objects.create(title='Test')

        process_task(task.id)
        task.refresh_from_db()

        assert task.status == Task.STATUS_DONE
        assert task.result == 'success'

    def test_process_task_odd_title(self):
        """Нечётная длина title → status=failed, result=error"""
        task = Task.objects.create(title='Hello')

        process_task(task.id)
        task.refresh_from_db()

        assert task.status == Task.STATUS_FAILED
        assert task.result == 'error'
