# Мини-сервис обработки задач
Приложение позволяет управлять задачами с асинхронной обработкой через очередь Celery + Redis.

## Оглавление

- [Особенности](#-особенности)
- [Требования](#-требования)
- [Установка](#-установка)
  - [Локальный запуск](#-локальный-запуск-рекомендуется-для-разработки)
  - [Запуск через Docker](#-запуск-через-docker-когда-доступен-docker-hub)
- [Тестирование приложения](#-тестирование-приложения)
- [Что можно улучшить в production](#-что-можно-улучшить-в-production)
- [Структура проекта](#-структура-проекты)

## Особенности
- Предоставление REST API для управления задачами через Django REST Framework.
- Создание, получение списка и детальной информации о задачах.
- Фильтрация задач по статусу через query-параметр ?status=....
- Пагинация ответов API.
- Асинхронная обработка задач через Celery + Redis (фондовый воркер).
- Бизнес-логика: длина title чётная → done/success, нечётная → failed/error.
- Имитация работы задачи (sleep 3 секунды).
- Индекс на поле status модели Task для оптимизации фильтрации.
- Разделение архитектуры: API (views/serializers), бизнес-логика (tasks.py), модели (models.py).
- Конфигурация БД: PostgreSQL.
- Покрытие тестами через pytest (создание, фильтрация, пагинация, бизнес-логика).
- Контейнеризация с использованием Docker и docker-compose.

## Требования
- Python 3.12
- Poetry
- Redis 5+
- PostgreSQL 15
- Docker и Docker Compose

## Установка
Локальный запуск (рекомендуется для разработки)
1. Клонируйте репозиторий:
    ```bash
    git clone https://github.com/MaxKryev/task-service
    cd task_service
2. Установите зависимости через Poetry:
   ```bash
    poetry install
3. Примените миграции базы данных:
    ```bash
    poetry run python manage.py migrate
4. Запустите сервер разработки:
    ```bash
    poetry run python manage.py runserver
5. Запустите Redis для асинхронной обработки:
    Скачайте Redis: https://github.com/tporadowski/redis/releases
    Запустите redis-server.exe
    В новом терминале запустите Celery worker:
    ```bash
    poetry run celery -A config worker --loglevel=info --pool=solo

Приложение будет доступно по адресу:
http://127.0.0.1:8000/api/tasks/

## Запуск через Docker (когда доступен Docker Hub)
Сборка Docker-образов требует доступа к Docker Hub. Требуется подключение к VPN.

1. Убедитесь, что установлены Docker и Docker Compose.
2. Запустите контейнеры:
    ```bash
    docker compose up --build 
3. Примените миграции внутри контейнера:
    ```bash
    docker compose exec web python manage.py migrate

## Тестирование приложения
Для запуска тестов введите следующую команду в консоли:
    ```bash

    docker compose exec web pytest tasks_app/tests/ -v

Тесты выполняют следующие проверки:
1. test_create_task — Создание задачи
2. test_list_tasks_with_pagination — Пагинация списка
3. test_filter_by_status — Фильтрация по статусу
4. test_get_single_task — Получение одной задачи
5. test_process_task_even_title — чётная длина title
6. test_process_task_odd_title — нечётная длина title

## Что можно улучшить в production
1. Мониторинг — Flower для визуализации очереди
2. Безопасность — секреты через .env
3. Логирование — логи для отправки в Sentry.
4. CI/CD — автотесты в GitLab CI, авто-деплой.
5. Кэширование — Redis cache для частых запросов списка задач.
6. Линтеры и автоформаттеры — автоматизация контроля качества кода.


## Структура проекта

```plaintext
.
├── config/
│   ├── __init__.py
│   ├── asgi.py                 # ASGI конфигурация
│   ├── celery.py               # Настройка Celery приложения
│   ├── settings.py             # Настройки Django (БД, REST, Celery)
│   ├── urls.py                 # Корневые URL маршруты
│   └── wsgi.py                 # WSGI конфигурация
├── tasks_app/
│   ├── __init__.py
│   ├── admin.py                # Регистрация модели в Django Admin
│   ├── apps.py                 # Конфигурация приложения
│   ├── models.py               # Модель Task с полями и индексом
│   ├── serializers.py          # DRF сериализатор для Task
│   ├── views.py                # ViewSet с фильтрацией и пагинацией
│   ├── tasks.py                # Celery задача process_task (бизнес-логика)
│   ├── urls.py                 # Маршруты API (/api/tasks/)
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_tasks.py       # Тесты API и бизнес-логики (pytest)
│   └── migrations/             # Миграции базы данных
│       ├── __init__.py
│       └── 0001_initial.py     # Миграция создания модели Tasks
├── pyproject.toml              # Зависимости Poetry и конфигурация pytest
├── poetry.lock                 # Зафиксированные версии зависимостей
├── Dockerfile                  # Образ приложения для Docker
├── docker-compose.yml          # web + worker + PostgreSQL + Redis в контейнерах
├── manage.py                   # Утилита управления Django
├── db.sqlite3                  # Файл базы данных SQLite
└── README.md                   # Описание проекта
