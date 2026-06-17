from django.contrib.auth.models import AbstractUser
from django.db import models

from users.managers import UserManager


class UserRoles(models.TextChoices):
    """Роли: первое значение хранится в БД, второе — человекочитаемое (для админки)."""
    USER = "user", "Пользователь"
    ADMIN = "admin", "Администратор"


class User(AbstractUser):
    username = None

    first_name = models.CharField(max_length=64, verbose_name="Имя", help_text="Укажите имя.")
    last_name = models.CharField(max_length=64, verbose_name="Фамилия", help_text="Укажите фамилию.")
    phone = models.CharField(max_length=20, verbose_name="Телефон", help_text="Укажите телефон.")
    email = models.EmailField(unique=True, verbose_name="Email", help_text="Укажите Email.")
    role = models.CharField(
        max_length=5, choices=UserRoles.choices, default=UserRoles.USER, verbose_name="Роль"
    )
    image = models.ImageField(upload_to="avatars/", null=True, blank=True, verbose_name="Аватар",
                              help_text="Добавьте аватар.")

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name", "phone"]

    objects = UserManager()

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    @property
    def is_admin(self) -> bool:
        return self.role == UserRoles.ADMIN

    def __str__(self) -> str:
        return self.email
