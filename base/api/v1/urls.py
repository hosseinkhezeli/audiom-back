from rest_framework.routers import DefaultRouter

from base.api.v1.views import ImageModelViewSet


router = DefaultRouter()

router.register("", ImageModelViewSet, basename="image")

urlpatterns = router.urls