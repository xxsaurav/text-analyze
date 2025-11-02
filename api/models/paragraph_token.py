from mongoengine import Document, ReferenceField, StringField, IntField


class ParagraphToken(Document):
    paragraph = ReferenceField('Paragraph', required=True)
    word = StringField(required=True)
    count = IntField(default=1)

    meta = {
        'collection': 'paragraph_tokens',
        'indexes': ['paragraph', 'word']
    }