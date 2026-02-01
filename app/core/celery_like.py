# app/core/celery_like.py
from huey import RedisHuey

huey = RedisHuey("rag-app")
