# STDLIB
import os

# THIRDPARTY
import redis

redis_url = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')

try:
    r = redis.from_url(redis_url)
    r.ping()
    print("Redis подключен")
    print(f"Версия: {r.info()['redis_version']}")
except redis.ConnectionError as e:
    print(f"Ошибка подключения: {e}")
except Exception as e:
    print(f"Ошибка: {e}")