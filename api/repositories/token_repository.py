from api.models.token import Token

class TokenRepository:
    @staticmethod
    def update_frequency(word_counts):
        for word, count in word_counts.items():
            token = Token.objects(word=word).first()
            if token:
                token.frequency += count
                token.save()
            else:
                Token(word=word, frequency=count).save()

    @staticmethod
    def get_top_words(limit=10):
        return Token.objects.order_by('-frequency').limit(limit)
