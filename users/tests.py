import pytest

from users.models import User

pytestmark = pytest.mark.django_db


def test_user_register(api_client):
    """Регистрация нового пользователя проходит и возвращает 201."""
    data = {
        "email": "new@test.ru",
        "first_name": "Пётр",
        "last_name": "Петров",
        "phone": "+79005554433",
        "password": "NewPass123!",
    }
    response = api_client.post("/users/register/", data)

    assert response.status_code == 201
    assert "password" not in response.data
    assert User.objects.filter(email="new@test.ru").exists()


def test_obtain_token(api_client, user):
    """По email и паролю выдаётся пара JWT-токенов."""
    response = api_client.post(
        "/api/token/",
        {"email": "user@test.ru", "password": "TestPass123!"},
    )

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data
