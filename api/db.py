# api/db.py
from mongoengine import connect
import os

def init_db():
    connect(
        db=os.getenv("MONGO_DB", "text_analyze"),
        host=os.getenv("MONGO_URI", "mongodb://mongo:27017/text_analyze")
    )
    print("✅ MongoDB connected using mongoengine")
