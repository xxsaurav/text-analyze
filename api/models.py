from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime
import re

client = MongoClient("mongodb://mongo:27017/")
db = client["text_analyze_db"]

class ParagraphRepository:
    @staticmethod
    def insert_paragraph(text: str):
        para_doc = {
            "text": text,
            "created_at": datetime.utcnow()
        }
        return db.paragraphs.insert_one(para_doc).inserted_id

    @staticmethod
    def insert_tokens(paragraph_id: str, text: str):
        tokens = re.findall(r"\b\w+\b", text.lower())
        token_docs = [
            {"paragraph_id": ObjectId(paragraph_id), "token": t}
            for t in tokens
        ]
        if token_docs:
            db.tokens.insert_many(token_docs)
        return len(token_docs)

    @staticmethod
    def count_paragraphs():
        return db.paragraphs.count_documents({})
