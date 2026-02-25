# STDLIB
import time
import logging
from celery import shared_task

# FIRSTPARTY
from .models import Task


logger = logging.getLogger()

@shared_task(bind=True, max_retries=3)
def process_task(self, task_id):
    """
    Фоновая задача обработки Task.

    Логика:
    1. Меняет статус на 'processing'
    2. Имитирует работу (sleep 3 сек)
    3. Если длина title чётная → status='done', result='success'
    4. Если длина title нечётная → status='failed', result='error'
    """
    try:
        task = Task.objects.get(id=task_id)

    except Task.DoesNotExist:
        logger.info(f'Задача {task_id} не найдена')
        return

    task.status = Task.STATUS_PROCESSING
    task.save(update_fields=['status', 'updated_at'])

    time.sleep(3)

    if len(task.title) % 2 == 0:
        task.status = Task.STATUS_DONE
        task.result = 'success'
    else:
        task.status = Task.STATUS_FAILED
        task.result = 'error'

    task.save(update_fields=['status', 'result', 'updated_at'])

    logger.info(f'Задача {task_id} выполняется: {task.status}')
