from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from api.services.paragraph_token_service import ParagraphTokenService
from api.services.paragraph_service import ParagraphService

import json

paragraph_service = ParagraphService()
paragraph_token_service = ParagraphTokenService()


@require_http_methods(["GET"])
def index(request):
    return JsonResponse({"message": "Paragraph API is up and running!"})


@csrf_exempt
@require_http_methods(["POST"])
def fetch_paragraph(request):
    """
    Fetches a new paragraph (50 sentences) from the API,
    tokenizes and stores it, and returns the paragraph.
    """
    try:
        paragraph = paragraph_service.fetch_and_store_paragraph()
        return JsonResponse({
            "message": "Paragraph stored successfully",
            "data": {
                "id": str(paragraph.id),
                "text": paragraph.text
            }
        }, status=201)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def search(request):
    """
    Accepts JSON:
    {
        "words": ["one", "two", "three"],
        "operator": "or" | "and"
    }
    Returns matching paragraphs.
    """
    try:
        body = json.loads(request.body)
        words = body.get("words", [])
        operator = body.get("operator", "or").lower()

        if not words:
            return JsonResponse({"error": "No search words provided"}, status=400)

        # paragraphs = paragraph_service.search_paragraphs(words, operator) // This is inefficient
        paragraphs = paragraph_token_service.get_paragraphs_for_words(words, operator)

        return JsonResponse({
            "count": len(paragraphs),
            "results": [{"id": str(p.id), "text": p.text} for p in paragraphs]
        })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
