from django.urls import path

from .views import (
    SignupAPIView,
    LoginAPIView,
    MeAPIView,
    AdminOnlyAPIView,
    LogoutAPIView,
    CandidateProfileAPIView,
    CompanyAPIView,
    JobCreateAPIView,
    JobListAPIView,
    ApplyJobAPIView
)

urlpatterns = [

    path("signup/", SignupAPIView.as_view()),
    path("login/", LoginAPIView.as_view()),
    path("me/", MeAPIView.as_view()),
    path("logout/", LogoutAPIView.as_view()),

    path("admin-only/", AdminOnlyAPIView.as_view()),

    path("profile/", CandidateProfileAPIView.as_view()),

    path("company/", CompanyAPIView.as_view()),

    path("jobs/create/", JobCreateAPIView.as_view()),
    path("jobs/", JobListAPIView.as_view()),

    path("jobs/<int:job_id>/apply/", ApplyJobAPIView.as_view()),
]