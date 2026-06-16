from django.urls import path

from users.views import PasswordResetConfirmView, PasswordResetView, UserRegisterView

urlpatterns = [
    path("register/", UserRegisterView.as_view(), name="user_register"),
    path("reset_password/", PasswordResetView.as_view(), name="password_reset"),
    path("reset_password_confirm/", PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
]
