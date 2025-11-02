import asyncio
import httpx
from api.repositories.token_repository import TokenRepository

class TokenService:
    def __init__(self):
        self.repo = TokenRepository()
        self.DICTIONARY_API = "https://api.dictionaryapi.dev/api/v2/entries/en/"

# we can catch this in redis or any other in memory store for saving network calls and better result
    async def _fetch_definition_async(self, client, word):
        try:
            print(word)
            resp = await client.get(f"{self.DICTIONARY_API}{word}", timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                return data[0]["meanings"][0]["definitions"][0]["definition"]
        except:
            pass
        return "Definition not found"

    def get_top_definitions(self, limit=10):
        tokens = self.repo.get_top_words(limit)
        async def fetch_all():
            async with httpx.AsyncClient() as client:
                tasks = [self._fetch_definition_async(client, t.word) for t in tokens]
                defs = await asyncio.gather(*tasks)
                return [
                    {"word": t.word, "frequency": t.frequency, "definition": defs[idx]}
                    for idx, t in enumerate(tokens)
                ]

        return asyncio.run(fetch_all())
