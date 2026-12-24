from django.core.serializers import python
from rest_framework import serializers
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = ("id", "username", "email", "password", "phone")
        read_only_fields = ("id",)

    def create(self, validated_data):
        user = User.objects.create_user(
            **validated_data,
            role=User.Role.RECEPTIONIST
        )
        return user



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "email", "phone", "role")