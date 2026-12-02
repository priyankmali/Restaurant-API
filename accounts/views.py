from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.serializers import *
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

# ForgotPassword packages
from django.contrib.auth.tokens import default_token_generator 
from django.core.mail import send_mail
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_str
from django.core.exceptions import ValidationError
from django.utils.encoding import force_bytes
from django.conf import settings 
from rest_framework.permissions import AllowAny

# Reset Password packages
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import get_user_model

#logout password
from rest_framework_simplejwt.tokens import RefreshToken



# Create your views here.

#Registration class
class RegisterView(APIView):

    def post(self,request):
        ser=UserRegistrationSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({'data':ser.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'erros':ser.errors},status=status.HTTP_400_BAD_REQUEST)

# Profile class--------------------------------------------------------------------------------------------
class UserProfile(APIView): 

    permission_classes = [IsAuthenticated]

    def get(self,request):
        try:
            user=request.user
            ser=UserProfileSerializer(user)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

#Byid
class UserProfileID(APIView):

    permission_classes = [IsAuthenticated]

    def put(self,request,id):
        user=User.objects.get(pk=id, id=request.user.id)
        ser=UserProfileSerializer(user,data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({'data':ser.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'errors':ser.errors},status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request,id):
        user=User.objects.get(pk=id, id=request.user.id)
        ser=UserProfileSerializer(user,data=request.data,partial=True)
        if ser.is_valid():
            ser.save()
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        else:
            return Response({'errors':ser.errors},status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,id):
        try:
            user=User.objects.get(pk=id, id=request.user.id)
            user.delete()
            return Response({'msg':'User Deletd Succssfully..'},status=status.HTTP_200_OK)
        except:
            return Response({'msg':'Something Went Wrong..'},status=status.HTTP_404_NOT_FOUND)


# class ForgotPassword
User = get_user_model()

class ForgotPasswordView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        ser = ForgotPasswordSerializer(data=request.data)

        if ser.is_valid():

            email = ser.validated_data['email']

            user = User.objects.filter(email__iexact=email,is_active=True).first()

            if user:
                uid = user.pk
                
                token = default_token_generator.make_token(user)

                reset_link = (f"http://127.0.0.1:8000/reset_password/"f"?uid={uid}&token={token}")

                send_mail(
                    subject='Password Reset Request',
                    message=f'Click the link to reset your password: {reset_link}',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[user.email],
                    fail_silently=False
                )

            return Response({'msg': 'If an account exists with this email, a reset link will be sent.'},status=status.HTTP_200_OK)

        return Response({'errors': ser.errors},status=status.HTTP_400_BAD_REQUEST)
    
# Reset Password
class ResetPasswordView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        ser = ResetPasswordSerializer(data=request.data)

        if ser.is_valid():

            uid = ser.validated_data['uid']
            token = ser.validated_data['token']

            try:
                user = User.objects.get(pk=uid)

            except User.DoesNotExist:
                return Response({'error': 'User does not exist.'},status=status.HTTP_404_NOT_FOUND)

            if not default_token_generator.check_token(user, token):
                return Response({'error': 'Invalid or expired reset token.'},status=status.HTTP_400_BAD_REQUEST)

            new_password = ser.validated_data['new_password']

            try:
                validate_password(new_password, user)

            except ValidationError as e:
                return Response({'errors': e.messages},status=status.HTTP_400_BAD_REQUEST)

            user.set_password(new_password)
            user.save()

            return Response({'msg': 'Password reset successfully.'},status=status.HTTP_200_OK)

        return Response({'errors': ser.errors},status=status.HTTP_400_BAD_REQUEST)

# logout--------------------------------------------------------------------------------------------------
class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        ser = LogoutSerializer(data=request.data)

        if ser.is_valid():

            try:
                refresh_token = ser.validated_data['refresh']

                token = RefreshToken(refresh_token)
                token.blacklist()

                return Response({'msg': 'Logout successfully.'},status=status.HTTP_200_OK)

            except Exception:
                return Response({'error': 'Invalid or expired refresh token.'},status=status.HTTP_400_BAD_REQUEST)

        return Response({'errors': ser.errors},status=status.HTTP_400_BAD_REQUEST)

