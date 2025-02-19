from django.urls import path, include


urlpatterns = [
    path("v1/image/", include(("base.api.v1.urls", "image"), namespace="v1")),
]