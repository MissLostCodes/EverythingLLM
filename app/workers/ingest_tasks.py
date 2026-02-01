from app.core.celery_like import huey
from app.rag.ingestion import ingest
import os

@huey.task()
def ingest_task(source_type, path_or_url, api_key):
    ingest(source_type, path_or_url, api_key)

    if source_type in ("pdf", "txt") and os.path.exists(path_or_url):
        os.remove(path_or_url)
