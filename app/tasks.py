# app/tasks.py
from .celery_app import cel
import time

@cel.task(bind=True)
def predictive_maintenance(self, machine_id: int):
    # placeholder predictive algorithm: sleep + fake result, replace with ML model later
    time.sleep(3)
    # store result to DB or push notification via API
    return {"machine_id": machine_id, "predict": "maintenance_due_in_3_days"}
