from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Task',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(help_text='Название задачи', max_length=255)),
                ('status', models.CharField(choices=[('new', 'New'), ('processing', 'Processing'), ('done', 'Done'), ('failed', 'Failed')], db_index=True, default='new', help_text='Статус задачи', max_length=20)),
                ('result', models.TextField(blank=True, help_text='Результат обработки', null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True, help_text='Время создания')),
                ('updated_at', models.DateTimeField(auto_now=True, help_text='Время последнего обновления')),
            ],
            options={
                'verbose_name': 'Task',
                'verbose_name_plural': 'Tasks',
                'ordering': ['-created_at'],
            },
        ),
    ]
