from adrf.viewsets import ReadOnlyModelViewSet
from rest_framework.exceptions import ValidationError
from rest_framework import status

from django.utils.translation import gettext_lazy as _
from django.db.models import Prefetch

from page.api.v1.serializers import PageOutputSerializer
from page.models import (
    Page,
    Row,
    AlbumRow,
    ArtistRow,
    TrackRow,
    VideoRow,
    PlaylistRow,
    SliderRow,
)
from playlist.models import PlaylistTag
from slider.models import SliderBanner


class PageReadOnlyViwset(ReadOnlyModelViewSet):

    serializer_class = PageOutputSerializer

    async def get_queryset(self):
        page_title = self.request.query_params.get('title')
        if not page_title:
            raise ValidationError("Page title is required", code=status.HTTP_400_BAD_REQUEST)
        return Page.objects.filter(
            title=page_title
        ).prefetch_related(
            Prefetch(
                'rows',
            ).prefetch_related(
                Prefetch(
                    'tracks',
                    queryset=TrackRow.objects.select_related('track'),
                ),
                Prefetch(
                    'videos',
                    queryset=VideoRow.objects.select_related('video'),
                ),
                Prefetch(
                    'artists',
                    queryset=ArtistRow.objects.select_related('artist'),
                ),
                Prefetch(
                    'albums',
                    queryset=AlbumRow.objects.select_related('album'),
                ),
                Prefetch(
                    'playlists',
                    queryset=(
                        PlaylistRow.objects
                        .select_related('playlist')
                        .prefetch_related(
                            Prefetch(
                                "playlist__tags",
                                queryset=PlaylistTag.objects.select_related("tag"),
                            ),
                        ).annotate(
                            tag_type="tag__type",
                        )
                    )
                ),
                Prefetch(
                    'sliders',
                    queryset=(
                        SliderRow.objects
                        .select_related('slider')
                        .prefetch_related(
                            Prefetch(
                                "slider__banners",
                                queryset=SliderBanner.objects.select_related("banner"),
                            ),
                        )
                    ),
                ),
            )
        )
