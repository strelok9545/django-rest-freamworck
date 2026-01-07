from django.urls import path
from .views import CarlistAPIView, CarDetailAPIView

urlpatterns = [
    path('cars/', CarlistAPIView.as_view()),
    path('cars/<int:pk>/', CarDetailAPIView.as_view()),
]
