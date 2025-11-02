# app/celery_app.py
from celery import Celery
import os

redis_url = os.getenv("REDIS_URL")  # set this from Render Key Value or managed Redis
cel = Celery(
    "mops",
    broker=redis_url,
    backend=redis_url
)
cel.conf.task_routes = {
    "app.tasks.*": {"queue":"mops"}
}
