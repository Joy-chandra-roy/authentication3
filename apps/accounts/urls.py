from django.urls import path
from .views import (
    RegisterAPIView,
    LoginAPIView,
    ProfileAPIView,
    AdminOnlyAPIView,
    PasswordResetAPIView
)

urlpatterns = [
    path('register/', RegisterAPIView.as_view()),
    path('login/', LoginAPIView.as_view()),
    path('profile/', ProfileAPIView.as_view()),
    path('admin-only/', AdminOnlyAPIView.as_view()),
    path('password-reset/', PasswordResetAPIView.as_view()),
]
