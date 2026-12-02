from django.urls import path
from accounts.views import*


urlpatterns=[
    #Register user
    path('register/',RegisterView.as_view(),name='register'),

    #user Profile 
    path('userProfile/',UserProfile.as_view(),name='userProfile'),
    path('userProfileID/<int:id>/',UserProfileID.as_view(),name='userProfileID'),

    # ForgotPassword
    path('forgot_password/', ForgotPasswordView.as_view(), name='forgot_password'),    

    # Reset Password
    path('reset_password/', ResetPasswordView.as_view(), name='reset_password'),

    # logout
    path('logOut/', LogoutView.as_view(), name='logOut')
]

