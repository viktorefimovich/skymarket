from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedDefaultRouter

from ads.views import AdViewSet, ReviewViewSet

router = DefaultRouter()
router.register("ads", AdViewSet, basename="ads")

# Вложенный роутер: /ads/{ad_pk}/reviews/
ads_router = NestedDefaultRouter(router, "ads", lookup="ad")
ads_router.register("reviews", ReviewViewSet, basename="ad-reviews")

urlpatterns = router.urls + ads_router.urls
