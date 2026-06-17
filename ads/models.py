from django.conf import settings
from django.db import models


class Ad(models.Model):
    """Объявление о товаре."""

    title = models.CharField(max_length=200, verbose_name="Название", help_text="Укажите название.")
    price = models.PositiveIntegerField(verbose_name="Цена", help_text="Укажите цену.")
    description = models.TextField(verbose_name="Описание", help_text="Укажите описание.")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ads",
        verbose_name="Автор",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Объявление"
        verbose_name_plural = "Объявления"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return self.title


class Review(models.Model):
    """Отзыв под объявлением."""

    text = models.TextField(verbose_name="Текст отзыва", help_text="Укажите текст отзыва.")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="Автор",
    )
    ad = models.ForeignKey(
        Ad,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="Объявление",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"Отзыв от {self.author} на {self.ad}"
