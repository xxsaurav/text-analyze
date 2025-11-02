from mongoengine import Document, StringField, DateTimeField, ReferenceField, CASCADE, ListField
from datetime import datetime

class Paragraph(Document):
    text = StringField(required=True)
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "paragraphs",
        "indexes": [
            "created_at"
        ]
    }
