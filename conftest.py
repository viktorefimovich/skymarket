import pytest
from rest_framework.test import APIClient

from users.models import User


@pytest.fixture
def api_client():
    """Клиент для отправки запросов к API в тестах."""
    return APIClient()


@pytest.fixture
def user(db):
    """Обычный пользователь. db — встроенная фикстура pytest-django, даёт доступ к тестовой БД."""
    return User.objects.create_user(
        email="user@test.ru",
        password="TestPass123!",
        first_name="Иван",
        last_name="Иванов",
        phone="+79001112233",
    )


@pytest.fixture
def admin(db):
    """Администратор."""
    return User.objects.create_superuser(
        email="admin@test.ru",
        password="AdminPass123!",
        first_name="Админ",
        last_name="Админов",
        phone="+79009998877",
    )


@pytest.fixture
def auth_client(api_client, user):
    """Пользователь, уже авторизованный под обычным пользователем."""
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def admin_client(api_client, admin):
    """Пользователь, авторизованный под админом."""
    api_client.force_authenticate(user=admin)
    return api_client
