from mongoengine import Document, StringField, IntField


class Token(Document):
    word = StringField(required=True, unique=True)
    frequency = IntField(default=0)

    meta = {
        'collection': 'tokens',
        'indexes': ['word']
    }