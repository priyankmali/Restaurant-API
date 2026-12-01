from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode




class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True,required=True)  

    class Meta:
        model = User
        fields = ('id','username','email','password')   

    def create(self, validated_data):
        user = User.objects.create_user(
            validated_data['username'],
            validated_data['email'],
            validated_data['password'],
        )

        return user


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = ['id','username','email']



class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(
        required=True
    )

    new_password = serializers.CharField(
        required=True
    )        


# Forgot Password
class ForgotPasswordSerializer(serializers.Serializer):

    email = serializers.EmailField()

    def validate_email(self, value):

        user = User.objects.filter(
            email__iexact=value
        ).first()

        if not user:
            raise serializers.ValidationError(
                "User with this email does not exist."
            )

        return value


# Reset Password
class ResetPasswordSerializer(serializers.Serializer):

    uid = serializers.CharField()

    token = serializers.CharField()

    new_password = serializers.CharField(
        write_only=True
    )

    confirm_password = serializers.CharField(
        write_only=True
    )

    def validate(self, attrs):

        # Check both passwords
        if attrs['new_password'] != attrs['confirm_password']:

            raise serializers.ValidationError(
                "Passwords do not match."
            )

        # Validate password strength
        validate_password(attrs['new_password'])

        # Decode UID
        try:
            uid = urlsafe_base64_decode(
                attrs['uid']
            ).decode()

            user = User.objects.get(pk=uid)

        except (ValueError, TypeError, User.DoesNotExist):

            raise serializers.ValidationError(
                "Invalid user ID."
            )

        # Verify token
        if not default_token_generator.check_token(
            user, attrs['token']
        ):

            raise serializers.ValidationError(
                "Invalid or expired reset token."
            )

        attrs['user'] = user

        return attrs

    def save(self):

        user = self.validated_data['user']

        user.set_password(
            self.validated_data['new_password']
        )

        user.save()

        return user