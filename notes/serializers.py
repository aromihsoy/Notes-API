from rest_framework import serializers
from .models import Note
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password as run_validate_password




User = get_user_model()


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["id", "title", "content", "is_done", "owner", "created_at", "updated_at"]
        read_only_fields = ["owner", "created_at", "updated_at"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "password"]
    
    def validate(self, attrs):
        user = User(username=attrs.get("username"))
        run_validate_password(attrs["password"], user=user)
        return attrs

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )