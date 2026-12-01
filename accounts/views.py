from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from rest_framework import status
from .serializers import*
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import AuthenticationFailed
from django.utils.http import urlsafe_base64_encode
from django.utils.http import urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.conf import settings


class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({"message": "User registered successfully","data": serializer.data},status=status.HTTP_201_CREATED)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)





#profile
class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = ProfileSerializer(request.user)

        return Response(serializer.data,status=status.HTTP_200_OK)

    def patch(self, request):

        serializer = ProfileSerializer(request.user, data=request.data, partial= True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
 




class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:

            refresh_token = request.data.get('refresh')

            if not refresh_token:
                return Response({"error": "Refresh token is required"},status=status.HTTP_400_BAD_REQUEST)

            token = RefreshToken(refresh_token)

            token.blacklist()

            return Response({"message": "Logout successful"},status=status.HTTP_200_OK)

        except Exception:

            return Response(
                {"error": "Invalid or expired refresh token"},status=status.HTTP_400_BAD_REQUEST)    


# Forgot Password    
class ForgotPasswordView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = ForgotPasswordSerializer(
            data=request.data
        )

        if serializer.is_valid():

            email = serializer.validated_data['email']

            user = User.objects.get(email__iexact=email)

            # Generate UID
            uid = urlsafe_base64_encode(
                force_bytes(user.pk)
            )

            # Generate token
            token = default_token_generator.make_token(user)

            # Create reset message
            subject = "Password Reset Request"

            message = f"""
Hello {user.username},

You requested a password reset.

Your UID is: {uid}

Your Reset Token is: {token}

Use these details to reset your password.

If you did not request this, ignore this email.
"""

            # Send email
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=False
            )

            return Response(
                {
                    "message": "Password reset email sent successfully."
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# Reset Password
class ResetPasswordView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = ResetPasswordSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "Password reset successfully."
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



