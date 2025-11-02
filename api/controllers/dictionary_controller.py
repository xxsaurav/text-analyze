from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from api.services.token_service import TokenService

token_service = TokenService()

@csrf_exempt
@require_http_methods(["GET"])
def top_definitions(request):
    """
    Returns definitions for top 10 frequent words
    found in all stored paragraphs.
    """
    try:
        data = token_service.get_top_definitions(limit=10)
        return JsonResponse({"top_words": data})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
