from . import views
from django.urls import path

urlpatterns = [
    path('', views.text_to_speech, name='convert_text_to_speech'),
]