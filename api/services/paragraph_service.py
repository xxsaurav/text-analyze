import requests
from api.repositories.paragraph_repository import ParagraphRepository
from api.repositories.paragraph_token_repository import ParagraphTokenRepository
from api.repositories.token_repository import TokenRepository
from api.models.paragraph_token import ParagraphToken
from api.utils.text_utils import tokenize_text

class ParagraphService:
    def __init__(self):
        self.repo = ParagraphRepository()
        self.token_repo = ParagraphTokenRepository()
        self.token_summary_repo = TokenRepository()

    def fetch_and_store_paragraph(self):
        # Fetch from external paragraph generator
        res = requests.get("http://metaphorpsum.com/paragraphs/50")
        res.raise_for_status()
        text = res.text.strip()

        # Save paragraph
        paragraph = self.repo.create(text)

        # Tokenize paragraph text
        word_counts = tokenize_text(text)

        # Store paragraph-specific tokens
        token_docs = [
            ParagraphToken(paragraph=paragraph, word=w, count=c)
            for w, c in word_counts.items()
        ]
        self.token_repo.bulk_insert(token_docs)

        # Update global token frequency
        self.token_summary_repo.update_frequency(word_counts)

        return paragraph

    def search_paragraphs(self, words, operator):
        return self.repo.search_paragraphs(words, operator)