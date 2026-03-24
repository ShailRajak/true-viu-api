from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import IsAdmin, IsCandidate   
from .models import CandidateProfile, Company, Job, Application
from .serializers import (
    SignupSerializer,
    LoginSerializer,
    CandidateProfileSerializer,
    CompanySerializer,
    JobSerializer,
    ApplicationSerializer
)


# =====================================
# SIGNUP
# =====================================
class SignupAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = SignupSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {"message": "User registered successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =====================================
# LOGIN
# =====================================
class LoginAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            }
        })


# =====================================
# CURRENT USER
# =====================================
class MeAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        return Response({
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role
        })


# =====================================
# ADMIN ONLY ROUTE
# =====================================
class AdminOnlyAPIView(APIView):

    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):

        return Response({
            "message": "Welcome Admin",
            "email": request.user.email,
            "role": request.user.role
        })


# =====================================
# USER ONLY ROUTE
# =====================================
class UserOnlyAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCandidate]

    def get(self, request):
        return Response({
            "message": "Welcome Candidate",
            "email": request.user.email,
            "role": request.user.role
        })


# =====================================
# CREATE / GET CANDIDATE PROFILE
# =====================================
class CandidateProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CandidateProfileSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def get(self, request):

        try:
            profile = CandidateProfile.objects.get(user=request.user)

            serializer = CandidateProfileSerializer(profile)

            return Response(serializer.data)

        except CandidateProfile.DoesNotExist:

            return Response(
                {"error": "Profile not found"},
                status=404
            )


# =====================================
# CREATE / GET COMPANY (RECRUITER)
# =====================================
class CompanyAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CompanySerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def get(self, request):

        try:

            company = Company.objects.get(user=request.user)

            serializer = CompanySerializer(company)

            return Response(serializer.data)

        except Company.DoesNotExist:

            return Response(
                {"error": "Company not found"},
                status=404
            )


# =====================================
# POST JOB
# =====================================
class JobCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = JobSerializer(data=request.data)

        if serializer.is_valid():

            company = Company.objects.get(user=request.user)

            serializer.save(company=company)

            return Response(serializer.data)

        return Response(serializer.errors, status=400)


# =====================================
# LIST ALL JOBS
# =====================================
class JobListAPIView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        jobs = Job.objects.filter(is_active=True)

        serializer = JobSerializer(jobs, many=True)

        return Response(serializer.data)


# =====================================
# APPLY TO JOB
# =====================================
class ApplyJobAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, job_id):

        try:

            job = Job.objects.get(id=job_id)

        except Job.DoesNotExist:

            return Response(
                {"error": "Job not found"},
                status=404
            )

        profile = CandidateProfile.objects.get(user=request.user)

        serializer = ApplicationSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(
                job=job,
                candidate=profile
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=400)


# =====================================
# LOGOUT
# =====================================
class LogoutAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:

            refresh_token = request.data["refresh"]

            token = RefreshToken(refresh_token)

            token.blacklist()

            return Response(
                {"message": "Logged out successfully"},
                status=status.HTTP_205_RESET_CONTENT
            )

        except Exception:

            return Response(
                {"error": "Invalid token"},
                status=status.HTTP_400_BAD_REQUEST
            )