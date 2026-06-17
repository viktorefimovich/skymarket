from drf_spectacular.utils import extend_schema
from django.conf import settings
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from users.models import User
from users.serializers import UserRegisterSerializer, PasswordResetSerializer, PasswordResetConfirmSerializer


class UserRegisterView(generics.CreateAPIView):
    """POST /users/register/ — создание нового пользователя."""

    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = (AllowAny,)


class PasswordResetView(APIView):
    """POST /users/reset_password/ — отправка письма со ссылкой сброса."""

    permission_classes = (AllowAny,)

    @extend_schema(request=PasswordResetSerializer)
    def post(self, request) -> Response:
        serializer = PasswordResetSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = User.objects.filter(email=serializer.validated_data["email"]).first()
        if user:
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            reset_url = f"{settings.PASSWORD_RESET_URL}/{uid}/{token}/"
            send_mail(
                subject="Skymarket password reset",
                message=f"To reset your password follow the link: {reset_url}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
            )
        return Response({"detail": "Если email зарегистрирован, письмо отправлено"})


class PasswordResetConfirmView(APIView):
    """POST /users/reset_password_confirm/ — установка нового пароля по uid и token."""

    permission_classes = (AllowAny,)

    @extend_schema(request=PasswordResetConfirmSerializer)
    def post(self, request) -> Response:
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        try:
            user_pk = urlsafe_base64_decode(data["uid"]).decode()
            user = User.objects.get(pk=user_pk)
        except (ValueError, User.DoesNotExist):
            return Response({"detail": "Неверная ссылка"}, status=status.HTTP_400_BAD_REQUEST)

        if not default_token_generator.check_token(user, data["token"]):
            return Response({"detail": "Токен невалиден или истёк"}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(data["new_password"])
        user.save()
        return Response({"detail": "Пароль изменён"})
