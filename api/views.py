from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from pymongo import MongoClient
from bson import ObjectId
import json
import re
from datetime import datetime

# Mongo connection
client = MongoClient("mongodb://mongo:27017/")
db = client["text_analyze_db"]

@csrf_exempt
def index(request):
    """Health check endpoint"""
    count = db.paragraphs.count_documents({})
    return JsonResponse({"status": "ok", "paragraphs": count})