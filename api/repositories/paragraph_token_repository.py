from api.models.paragraph_token import ParagraphToken

class ParagraphTokenRepository:
    @staticmethod
    def bulk_insert(tokens):
        ParagraphToken.objects.insert(tokens, load_bulk=False)

    @staticmethod
    def find_paragraphs_by_words(words, operator):
        print("find_paragraphs_by_words args",words, operator)
        if operator == 'and':
            paragraph_ids = None
            for word in words:
                ids = set(ParagraphToken.objects(word=word).distinct('paragraph'))
                paragraph_ids = ids if paragraph_ids is None else paragraph_ids & ids
            return list(paragraph_ids or [])
        else:  # OR
            ids = ParagraphToken.objects(word__in=words).distinct('paragraph')
            return list(ids)
