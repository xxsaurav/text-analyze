from api.repositories.paragraph_token_repository import ParagraphTokenRepository

class ParagraphTokenService:
    def __init__(self):
        self.repo = ParagraphTokenRepository()

    def get_paragraphs_for_words(self, words, operator):
        return self.repo.find_paragraphs_by_words(words, operator)
