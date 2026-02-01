from app.core.celery_like import huey
from app.workers import ingest_tasks

if __name__ == "__main__":
    huey.consumer_main()
