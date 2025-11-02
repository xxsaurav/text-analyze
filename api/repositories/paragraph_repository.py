from api.models.paragraph import Paragraph
from api.models.paragraph_token import ParagraphToken


class ParagraphRepository:
    @staticmethod
    def create(text: str) -> Paragraph:
        return Paragraph(text=text).save()

    @staticmethod
    def get_all():
        return Paragraph.objects()

    @staticmethod
    def get_by_ids(ids):
        return Paragraph.objects(id__in=ids)


    def search_paragraphs(self, words, operator):
        print("search_paragraphs args", words, operator)
        """
        Search paragraphs by words with AND/OR operator.
        """
        # Find paragraph IDs that contain those words
        if operator == "and":
            # paragraphs that contain ALL words
            paragraph_ids = None
            for word in words:
                token_qs = ParagraphToken.objects(word=word).only('paragraph')
                ids_for_word = [str(t.paragraph.id) for t in token_qs]

                if paragraph_ids is None:
                    paragraph_ids = set(ids_for_word)
                else:
                    paragraph_ids &= set(ids_for_word)

            if not paragraph_ids:
                return []
            return Paragraph.objects(id__in=list(paragraph_ids))

        else:  # OR
            token_qs = ParagraphToken.objects(word__in=words).only('paragraph')
            paragraph_ids = {t.paragraph.id for t in token_qs}
            return Paragraph.objects(id__in=list(paragraph_ids))
