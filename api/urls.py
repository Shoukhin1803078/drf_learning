from django.urls import path
from . import views
from .views import StudentListAPIView, StudentDetailAPIView, TeachingListAPIView, TeachingDetailAPIView

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', StudentListAPIView.as_view(), name='student-list'),
    path('students/<int:pk>/', StudentDetailAPIView.as_view(), name='student-detail'),
    path('teachings/', TeachingListAPIView.as_view(), name='teaching-list'),
    path('teachings/<int:pk>/', TeachingDetailAPIView.as_view(), name='teaching-detail'),
]
