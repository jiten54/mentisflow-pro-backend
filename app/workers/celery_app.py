
from celery import Celery
import os

celery = Celery(
    "worker",
    broker=os.getenv("CELERY_BROKER_URL"),
    backend=os.getenv("CELERY_RESULT_BACKEND")
)

@celery.task
def process_ai(prompt):
    return f"Processed async AI: {prompt}"
