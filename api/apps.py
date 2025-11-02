from django.apps import AppConfig
from mongoengine import connect
import os

class ApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api"

    def ready(self):
        connect(
            db=os.getenv("MONGO_DB", "text_analyze"),
            host=os.getenv("MONGO_URI", "mongodb://mongo:27017/text_analyze")
        )
