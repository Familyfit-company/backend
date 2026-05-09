from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import CustomUser
from .services import role_from_date_of_birth


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ("email", "name", "date_of_birth", "password")

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        dob = validated_data["date_of_birth"]
        role = role_from_date_of_birth(dob)
        user = CustomUser.objects.create_user(password=password, role=role, **validated_data)
        return user


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ("name", "date_of_birth")

    def update(self, instance, validated_data):
        if "date_of_birth" in validated_data:
            instance.role = role_from_date_of_birth(validated_data["date_of_birth"])
        return super().update(instance, validated_data)


class UserPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ("id", "email", "name", "date_of_birth", "role", "family")
