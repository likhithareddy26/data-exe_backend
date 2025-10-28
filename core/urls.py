from django.urls import path
from .views import home, extract_text

urlpatterns = [
    path('health/', home, name='health'),
    path('extract/', extract_text, name='extract'),
]
