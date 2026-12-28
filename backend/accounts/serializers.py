from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import Role, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "role", "is_active"]
        read_only_fields = fields


class RegisterSerializer(serializers.ModelSerializer):
    """Public sign-up. There is no role field, so it always creates a patient."""
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta:
        model = User
        fields = ["username", "email", "password", "first_name", "last_name"]

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("This email is already registered.")
        return value.lower()

    def validate(self, data):
        candidate = User(**{k: v for k, v in data.items() if k not in ("password", "role")})
        try:
            validate_password(data["password"], candidate)
        except DjangoValidationError as error:
            raise serializers.ValidationError({"password": error.messages})
        return data

    def create(self, data):
        return User.objects.create_user(**data)


class StaffCreateSerializer(RegisterSerializer):
    """Used only by administrators, who choose the role."""
    role = serializers.ChoiceField(choices=Role.choices)

    class Meta(RegisterSerializer.Meta):
        fields = RegisterSerializer.Meta.fields + ["role"]


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["role", "is_active"]


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(trim_whitespace=False)

    def validate(self, data):
        user = authenticate(self.context["request"], **data)
        if user is None:  # same message for bad username, bad password, inactive
            raise serializers.ValidationError("Invalid username or password.")
        data["user"] = user
        return data
