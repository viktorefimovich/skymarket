from rest_framework.pagination import PageNumberPagination


class AdPagination(PageNumberPagination):
    """Постраничный вывод объявлений: максимум 4 на странице."""

    page_size = 4
