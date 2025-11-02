from django.urls import path
from api.controllers import paragraph_controller, dictionary_controller

urlpatterns = [
    # Paragraph endpoints
    path('fetch/', paragraph_controller.fetch_paragraph, name='fetch_paragraph'),
    path('search/', paragraph_controller.search, name='search'),

    # Dictionary endpoints
    path('dictionary/', dictionary_controller.top_definitions, name='top_definitions'),
]
