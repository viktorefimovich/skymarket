from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from ads.models import Ad, Review
from ads.paginators import AdPagination
from ads.serializers import AdDetailSerializer, AdSerializer, ReviewSerializer


class AdViewSet(viewsets.ModelViewSet):
    """CRUD для объявлений + поиск по названию + пагинация."""

    queryset = Ad.objects.all()
    pagination_class = AdPagination
    filter_backends = (DjangoFilterBackend, SearchFilter)
    search_fields = ("title",)

    def get_serializer_class(self):
        if self.action == "retrieve":
            return AdDetailSerializer
        return AdSerializer

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            permission_classes = (IsAuthenticatedOrReadOnly,)
        else:
            permission_classes = (IsAuthenticated,)
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):
    """CRUD для отзывов под конкретным объявлением."""

    serializer_class = ReviewSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Review.objects.filter(ad_id=self.kwargs["ad_pk"])

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, ad_id=self.kwargs["ad_pk"])
