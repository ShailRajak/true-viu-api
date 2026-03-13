from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils import timezone
from django.conf import settings
from .managers import UserManager


# =====================================
# USER MODEL (AUTHENTICATION)
# =====================================
class User(AbstractBaseUser, PermissionsMixin):

    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("candidate", "Candidate"),
        ("recruiter", "Recruiter"),
    )

    name = models.CharField(max_length=191)

    email = models.EmailField(
        max_length=191,
        unique=True
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="candidate"
    )

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    def __str__(self):
        return self.email


# =====================================
# CANDIDATE PROFILE
# =====================================
class CandidateProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    # Personal Info
    first_name = models.CharField(max_length=191)
    last_name = models.CharField(max_length=191)

    phone_number = models.CharField(max_length=20)

    date_of_birth = models.DateField(null=True, blank=True)

    gender = models.CharField(max_length=20)

    address = models.TextField()

    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=20)
    country = models.CharField(max_length=100)

    # Education
    highest_education = models.CharField(max_length=200)
    university = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200)

    graduation_year = models.IntegerField(null=True, blank=True)
    gpa = models.CharField(max_length=10, blank=True)

    additional_education = models.JSONField(blank=True, null=True)

    # Work Experience
    current_company = models.CharField(max_length=200, blank=True)
    current_position = models.CharField(max_length=200, blank=True)
    current_start_date = models.DateField(null=True, blank=True)

    previous_companies = models.JSONField(blank=True, null=True)

    total_experience = models.CharField(max_length=50)

    skills = models.JSONField(blank=True, null=True)
    current_skill = models.CharField(max_length=200, blank=True)

    # Professional Links
    linkedin_profile = models.URLField(blank=True)
    portfolio = models.URLField(blank=True)

    # Documents
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)

    cover_letter = models.TextField(blank=True)

    # Interview Preferences
    preferred_date = models.DateField(null=True, blank=True)
    preferred_time = models.TimeField(null=True, blank=True)

    time_zone = models.CharField(max_length=100)

    interview_type = models.CharField(max_length=100)

    availability = models.JSONField(blank=True, null=True)

    # Additional
    languages = models.JSONField(blank=True, null=True)
    current_language = models.CharField(max_length=100, blank=True)

    certifications = models.JSONField(blank=True, null=True)
    current_certification = models.CharField(max_length=200, blank=True)

    achievements = models.TextField(blank=True)

    references = models.JSONField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} profile"


# =====================================
# COMPANY / RECRUITER PROFILE
# =====================================
class Company(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="company"
    )

    company_name = models.CharField(max_length=200)

    industry = models.CharField(max_length=200)

    website = models.URLField(blank=True)

    company_size = models.CharField(max_length=100)

    headquarters = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name


# =====================================
# JOB POSTINGS
# =====================================
class Job(models.Model):

    EMPLOYMENT_TYPES = (
        ("full_time", "Full Time"),
        ("part_time", "Part Time"),
        ("contract", "Contract"),
        ("internship", "Internship"),
        ("remote", "Remote"),
    )

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=200)

    employment_type = models.CharField(
        max_length=50,
        choices=EMPLOYMENT_TYPES
    )

    salary_min = models.IntegerField(null=True, blank=True)
    salary_max = models.IntegerField(null=True, blank=True)

    skills_required = models.JSONField(blank=True, null=True)

    experience_required = models.CharField(max_length=100)

    posted_at = models.DateTimeField(auto_now_add=True)

    deadline = models.DateField(null=True, blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


# =====================================
# JOB APPLICATIONS
# =====================================
class Application(models.Model):

    STATUS_CHOICES = (
        ("applied", "Applied"),
        ("shortlisted", "Shortlisted"),
        ("interview", "Interview"),
        ("rejected", "Rejected"),
        ("hired", "Hired"),
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    candidate = models.ForeignKey(
        CandidateProfile,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    resume = models.FileField(upload_to="applications/resumes/", null=True, blank=True)

    cover_letter = models.TextField(blank=True)

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="applied"
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.candidate.user.email} → {self.job.title}"
