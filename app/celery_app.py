"""
Configuración de Celery
"""

from celery import Celery

celery_app = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

# 🔥 IMPORTANTE: autodiscovery de tasks
celery_app.autodiscover_tasks(["app"])