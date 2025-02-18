from adrf.routers import DefaultRouter

from django.urls import path

from page.api.v1.views import (
    PageReadOnlyViwset,
    PageModelViewSet,
    RowModelViewSet,
    TrackRowModelViewSet,
    VideoRowModelViewSet,
    ArtistRowModelViewSet,
    AlbumRowModelViewSet,
    PlaylistRowModelViewSet,
    SliderRowModelViewSet,
)


router = DefaultRouter()

router.register("", PageModelViewSet, basename="page")
router.register("row/", RowModelViewSet, basename="row")
router.register("track-row/", TrackRowModelViewSet, basename="track-row")
router.register("video-row/", VideoRowModelViewSet, basename="video-row")
router.register("artist-row/", ArtistRowModelViewSet, basename="artist-row")
router.register("album-row/", AlbumRowModelViewSet, basename="album-row")
router.register("playlist-row/", PlaylistRowModelViewSet, basename="playlist-row")
router.register("slider-row/", SliderRowModelViewSet, basename="slider-row")

urlpatterns = [
    path("structure/", PageReadOnlyViwset.as_view(), name="page-structure"),
]

urlpatterns += router.urls