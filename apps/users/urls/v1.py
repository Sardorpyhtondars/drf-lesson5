from django.urls import path

from apps.users.views import (
    RegisterView,
    LoginView,
    LogoutView,
    ProfileAPIView,
    PasswordResetRequestAPIView,
)

app_name = "users"

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileAPIView.as_view(), name='profile'),
    path('password-reset/', PasswordResetRequestAPIView.as_view(), name='password-reset'),
]
