# Skymarket

Backend-часть сайта объявлений: пользователи публикуют объявления о товарах,
оставляют под ними отзывы и ищут нужное по названию. Реализованы регистрация,
JWT-аутентификация, сброс пароля по email, ролевая модель доступа
(пользователь / администратор) и документация API через Swagger.

## Стек технологий

- Python 3.12
- Django + Django REST Framework
- PostgreSQL
- JWT-аутентификация (djangorestframework-simplejwt)
- django-filter — поиск по названию
- drf-spectacular — Swagger / OpenAPI
- Poetry — управление зависимостями
- Docker + docker-compose
- pytest — тестирование
- flake8 — линтер (max-line-length = 119)

## Возможности

- Регистрация и аутентификация пользователей по email + JWT
- Роли: `user` и `admin`
- Восстановление пароля через email (uid + token)
- CRUD для объявлений: пользователь правит свои, админ — любые
- Отзывы под объявлениями (вложенные эндпоинты)
- Поиск объявлений по названию: `GET /ads/?search=...`
- Пагинация: не более 4 объявлений на странице

## Переменные окружения

Создай в корне файл `.env` по образцу `.env.example`:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=skymarket
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=127.0.0.1
DB_PORT=5432
```

`DB_HOST=127.0.0.1` — для локального запуска. В Docker значение
переопределяется на `db` в `docker-compose.yml`.

## Запуск локально

Требуется установленный и запущенный PostgreSQL с созданной базой `skymarket`.

```bash
# установка зависимостей
poetry install

# применение миграций
python manage.py migrate

# создание администратора
python manage.py createsuperuser

# запуск сервера
python manage.py runserver
```

Приложение будет доступно на http://127.0.0.1:8000

## Запуск через Docker

```bash
# сборка образа и запуск приложения вместе с базой данных
docker compose up --build
```

Создание администратора в контейнере (контейнеры должны быть запущены):

```bash
docker compose exec app python manage.py createsuperuser
```

Остановка:

```bash
docker compose down
```

## Документация API

После запуска доступна интерактивная документация Swagger:

- Swagger UI: http://127.0.0.1:8000/api/docs/
- Схема OpenAPI: http://127.0.0.1:8000/api/schema/

## Основные эндпоинты

| Метод        | Эндпоинт                         | Описание                   | Доступ          |
|--------------|----------------------------------|----------------------------|-----------------|
| POST         | `/users/register/`               | Регистрация                | Все             |
| POST         | `/api/token/`                    | Получение пары JWT-токенов | Все             |
| POST         | `/api/token/refresh/`            | Обновление access-токена   | Все             |
| POST         | `/users/reset_password/`         | Запрос на сброс пароля     | Все             |
| POST         | `/users/reset_password_confirm/` | Подтверждение сброса       | Все             |
| GET          | `/ads/`                          | Список объявлений          | Все             |
| POST         | `/ads/`                          | Создать объявление         | Авторизованные  |
| GET          | `/ads/{id}/`                     | Одно объявление с отзывами | Авторизованные  |
| PATCH/DELETE | `/ads/{id}/`                     | Изменить/удалить           | Автор или админ |
| GET/POST     | `/ads/{ad_id}/reviews/`          | Отзывы объявления          | Авторизованные  |
| PATCH/DELETE | `/ads/{ad_id}/reviews/{id}/`     | Изменить/удалить отзыв     | Автор или админ |

## Тесты

```bash
# прогон всех тестов с отчётом о покрытии
pytest

# подробный вывод
pytest -v
```

## Проверка стиля

```bash
flake8 .
```
