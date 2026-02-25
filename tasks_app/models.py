# THIRDPARTY
from django.db import models


class Task(models.Model):
    """Модель задачи для асинхронной обработки"""

    STATUS_NEW = 'new'
    STATUS_PROCESSING = 'processing'
    STATUS_DONE = 'done'
    STATUS_FAILED = 'failed'

    STATUS_CHOICES = [
        (STATUS_NEW, 'New'),
        (STATUS_PROCESSING, 'Processing'),
        (STATUS_DONE, 'Done'),
        (STATUS_FAILED, 'Failed'),
    ]

    title = models.CharField(
        max_length=255,
        help_text='Название задачи'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_NEW,
        db_index=True,
        help_text='Статус задачи'
    )
    result = models.TextField(
        null=True,
        blank=True,
        help_text='Результат обработки'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='Время создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Время последнего обновления'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return f'{self.title} [{self.status}]'
