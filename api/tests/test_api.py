import json
from django.test import TestCase, Client
from unittest.mock import patch
from api.models.paragraph import Paragraph
from api.models.paragraph_token import ParagraphToken


class ParagraphApiTests(TestCase):
    def setUp(self):
        self.client = Client()

    # -------- FETCH API TESTS --------
    @patch("api.services.paragraph_service.requests.get")
    def test_fetch_paragraph_success(self, mock_get):
        """Fetch API should create paragraphs and tokens."""
        mock_get.return_value.status_code = 200
        mock_get.return_value.text = "Hello world. Django test paragraph."

        response = self.client.post("/fetch/")

        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertIn("paragraphs_created", data)
        self.assertGreaterEqual(data["paragraphs_created"], 1)
        self.assertTrue(Paragraph.objects.count() > 0)
        self.assertTrue(ParagraphToken.objects.count() > 0)

    @patch("api.services.paragraph_service.requests.get")
    def test_fetch_paragraph_external_api_failure(self, mock_get):
        """Should handle external API failure gracefully."""
        mock_get.side_effect = Exception("Network error")

        response = self.client.post("/fetch/")
        self.assertEqual(response.status_code, 500)
        data = json.loads(response.content)
        self.assertIn("error", data)
        self.assertIn("Network error", data["error"])

    # -------- SEARCH API TESTS --------
    def setUp_paragraphs(self):
        """Helper to create test data."""
        p1 = Paragraph.objects.create(text="The quick brown fox jumps over the lazy dog")
        p2 = Paragraph.objects.create(text="A slow turtle walks under the bridge")
        p3 = Paragraph.objects.create(text="Dogs are friendly animals")

        ParagraphToken.objects.create(paragraph=p1, word="quick", count=1)
        ParagraphToken.objects.create(paragraph=p1, word="dog", count=1)
        ParagraphToken.objects.create(paragraph=p2, word="turtle", count=1)
        ParagraphToken.objects.create(paragraph=p3, word="dog", count=1)
        ParagraphToken.objects.create(paragraph=p3, word="friendly", count=1)

        return [p1, p2, p3]

    def test_search_or_operator(self):
        self.setUp_paragraphs()
        payload = {"words": ["dog", "turtle"], "operator": "or"}

        response = self.client.post(
            "/search/",
            data=json.dumps(payload),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertGreaterEqual(data["count"], 2)

    def test_search_and_operator(self):
        self.setUp_paragraphs()
        payload = {"words": ["dog", "friendly"], "operator": "and"}

        response = self.client.post(
            "/search/",
            data=json.dumps(payload),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data["count"], 1)
        self.assertIn("friendly", data["results"][0]["text"].lower())

    def test_search_no_words(self):
        response = self.client.post(
            "/search/",
            data=json.dumps({}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertEqual(data["error"], "No search words provided")

    def test_search_invalid_operator(self):
        self.setUp_paragraphs()
        payload = {"words": ["dog"], "operator": "invalid"}

        response = self.client.post(
            "/search/",
            data=json.dumps(payload),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)  # should still default to OR

    # -------- DICTIONARY API TESTS --------
    def test_dictionary_top_definitions_success(self):
        """Test dictionary API returns correct word frequencies."""
        self.setUp_paragraphs()

        response = self.client.get("/dictionary/")
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.content)
        self.assertIn("top_definitions", data)
        self.assertGreaterEqual(len(data["top_definitions"]), 1)
        self.assertIn("word", data["top_definitions"][0])
        self.assertIn("count", data["top_definitions"][0])

    def test_dictionary_top_definitions_empty(self):
        """Should handle empty DB gracefully."""
        response = self.client.get("/dictionary/")
        self.assertEqual(response.status_code, 200)

        data = json.loads(response.content)
        self.assertEqual(data["top_definitions"], [])
