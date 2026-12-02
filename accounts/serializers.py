from rest_framework import serializers
from django.contrib.auth.models import User

#Registration Serializers--------------------------------------------------------------------
class UserRegistrationSerializer(serializers.ModelSerializer):

    password=serializers.CharField(write_only=True)

    class Meta:
        model=User

        fields=['id','username','email','password']

    def create(self,validated_data):
        user=User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email']
        )
        return user

#UserProfileSerializer------------------------------------------------------------------------
class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model=User

        fields = ['id','username','email','first_name','last_name']
        read_only_fields=['id']

# ForgotPassword Serializer-----------------------------------------------------------------
class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()

#Reset Password-----------------------------------------------------------------------------
class ResetPasswordSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError(
                "Password and confirm password do not match."
            )

        return data
    
# Logout serializers-------------------------------------------------------------------------
class LogoutSerializer(serializers.Serializer):

    refresh = serializers.CharField()

    



        