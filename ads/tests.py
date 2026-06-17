import pytest

from ads.models import Ad

pytestmark = pytest.mark.django_db


def test_ad_list_anonymous(api_client):
    """Аноним может получить список объявлений."""

    response = api_client.get("/ads/")
    assert response.status_code == 200


def test_ad_retrieve_anonymous(api_client, user):
    """Аноним не может смотреть одно объявление — нужна авторизация."""

    ad = Ad.objects.create(title="Тест", price=100, description="...", author=user)
    response = api_client.get(f"/ads/{ad.id}/")
    assert response.status_code == 401


def test_ad_create(auth_client, user):
    """Авторизованный пользователь создаёт объявление, автор подставляется сам."""

    data = {"title": "Дрель", "price": 5000, "description": "Новая"}
    response = auth_client.post("/ads/", data)

    assert response.status_code == 201
    assert response.data["author"] == user.email


def test_ad_pagination(auth_client, user):
    """На странице не больше 4 объявлений."""

    for i in range(6):
        Ad.objects.create(title=f"Ad {i}", price=100, description="...", author=user)

    response = auth_client.get("/ads/")
    assert response.status_code == 200
    assert len(response.data["results"]) == 4
    assert response.data["count"] == 6


def test_ad_search(auth_client, user):
    """Поиск по названию находит нужное объявление."""

    Ad.objects.create(title="Телефон Samsung", price=100, description="...", author=user)
    Ad.objects.create(title="Ноутбук", price=200, description="...", author=user)

    response = auth_client.get("/ads/?search=Телефон")
    assert response.status_code == 200
    assert response.data["count"] == 1


def test_foreign_ad_edit_forbidden(api_client, user, admin):
    """Проверяем что чужое объявление редактировать нельзя."""

    ad = Ad.objects.create(title="Чужое", price=100, description="...", author=admin)
    api_client.force_authenticate(user=user)
    response = api_client.patch(f"/ads/{ad.id}/", {"title": "Взлом"})
    assert response.status_code == 403


def test_admin_edits_any_ad(admin_client, user):
    """Проверяем что админ может редактировать любое объявление."""

    ad = Ad.objects.create(title="Юзерское", price=100, description="...", author=user)
    response = admin_client.patch(f"/ads/{ad.id}/", {"title": "Поправлено админом"})
    assert response.status_code == 200
