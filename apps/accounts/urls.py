from django.urls import path
from .views import (
    SignupAPIView,
    LoginAPIView,
    MeAPIView,
    AdminOnlyAPIView,
    UserOnlyAPIView,
    LogoutAPIView
)

urlpatterns = [
    path("signup/", SignupAPIView.as_view()),
    path("login/", LoginAPIView.as_view()),
    path("me/", MeAPIView.as_view()),
    path("admin-only/", AdminOnlyAPIView.as_view()),
    path("user-only/", UserOnlyAPIView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
]
