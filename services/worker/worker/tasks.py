import os

import redis
from celery import Celery

BROKER = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
app = Celery("worker", broker=BROKER)
store = redis.Redis.from_url(BROKER)


@app.task
def add(x, y):
    return x + y
