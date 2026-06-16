from rest_framework import serializers

from ads.models import Ad, Review


class ReviewSerializer(serializers.ModelSerializer):
    """Отзыв. author и ad проставляются автоматически во view, поэтому read_only."""

    author = serializers.SlugRelatedField(slug_field="email", read_only=True)

    class Meta:
        model = Review
        fields = ("id", "text", "author", "ad", "created_at")
        read_only_fields = ("ad",)


class AdSerializer(serializers.ModelSerializer):
    """Списочный/CRUD сериализатор объявления."""

    author = serializers.SlugRelatedField(slug_field="email", read_only=True)

    class Meta:
        model = Ad
        fields = ("id", "title", "price", "description", "author", "created_at")


class AdDetailSerializer(serializers.ModelSerializer):
    """Детальный сериализатор: объявление + вложенные отзывы."""

    author = serializers.SlugRelatedField(slug_field="email", read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Ad
        fields = ("id", "title", "price", "description", "author", "created_at", "reviews")
