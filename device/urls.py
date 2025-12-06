# scanner/urls.py
from django.urls import path
from .views import capture

urlpatterns = [
    path('capture/', capture, name='capture_fingerprint'),
]
