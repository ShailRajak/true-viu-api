from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User


# -------------------------
# SIGNUP
# -------------------------
class SignupSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("name", "email", "password", "confirm_password", "role")
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def validate(self, data):
        password = data.get("password")
        confirm_password = data.get("confirm_password")
        role = data.get("role", "user")
        email = data.get("email")

        if password != confirm_password:
            raise serializers.ValidationError("Passwords do not match")

        if len(password) < 8:
            raise serializers.ValidationError(
                "Password must be at least 8 characters long"
            )

        if role == "admin":
            raise serializers.ValidationError(
                "Admin account cannot be created from signup"
            )

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email already registered")

        return data

    def create(self, validated_data):
        validated_data.pop("confirm_password")

        user = User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            name=validated_data.get("name"),
            role=validated_data.get("role", "user")
        )

        return user


# -------------------------
# LOGIN
# -------------------------
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, data):
        user = authenticate(
            email=data["email"],
            password=data["password"]
        )

        if not user:
            raise serializers.ValidationError("Invalid email or password")

        if not user.is_active:
            raise serializers.ValidationError("User account is disabled")

        data["user"] = user
        return data
