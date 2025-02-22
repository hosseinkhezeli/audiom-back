from asgiref.sync import sync_to_async
from adrf.views import APIView
from adrf.viewsets import ModelViewSet
from rest_framework.exceptions import ValidationError
from rest_framework import status
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from django.utils.translation import gettext_lazy as _
from django.core.cache import caches
from django.conf import settings

from page.api.v1.serializers import (
    PageModelSerializer,
    RowModelSerializer,
    TrackRowModelSerializer,
    VideoRowModelSerializer,
    ArtistRowModelSerializer,
    AlbumRowModelSerializer,
    PlaylistRowModelSerializer,
    SliderRowModelSerializer,
)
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
from page.utils import PageBuilderV1
from playlist.models import PlaylistTag
from slider.models import SliderBanner


class PageReadOnlyViwset(APIView):

    @extend_schema(
        parameters=[
            OpenApiParameter("title", OpenApiTypes.STR)
        ],
    )
    async def get(self, request, *args, **kwargs):
        page_title = self.request.query_params.get("title")
        if not page_title:
            raise ValidationError(
                "Page title is required", code=status.HTTP_400_BAD_REQUEST
            )
        # language_code = self.request.headers.get(
        #     "accept-language", settings.DEFAULT_CONTENT_LANGUAGE
        # )
        language_code = None
        if not language_code:
            language_code = settings.DEFAULT_CONTENT_LANGUAGE
        default_cache = caches["default"]
        page = await default_cache.aget(
            await sync_to_async(PageBuilderV1.get_cache_key)(page_title, language_code)
        )
        if not page:
            builder = PageBuilderV1(language_code=language_code, page_title=page_title)
            page = await sync_to_async(builder.build)(return_result=True)
        if not page:
            raise ValidationError(_("Page not found"), code=status.HTTP_404_NOT_FOUND)
        return Response(data=page, status=status.HTTP_200_OK)


class PageModelViewSet(ModelViewSet):

    serializer_class = PageModelSerializer

    def get_queryset(self):
        return Page.objects.all()
    

class RowModelViewSet(ModelViewSet):

    serializer_class = RowModelSerializer

    def get_queryset(self):
        return Row.objects.all()
    

class TrackRowModelViewSet(ModelViewSet):

    serializer_class = TrackRowModelSerializer

    def get_queryset(self):
        return TrackRow.objects.all()
    

class VideoRowModelViewSet(ModelViewSet):
    
    serializer_class = VideoRowModelSerializer

    def get_queryset(self):
        return VideoRow.objects.all()
    

class ArtistRowModelViewSet(ModelViewSet):
    
    serializer_class = ArtistRowModelSerializer

    def get_queryset(self):
        return ArtistRow.objects.all()
    

class AlbumRowModelViewSet(ModelViewSet):

    serializer_class = AlbumRowModelSerializer

    def get_queryset(self):
        return AlbumRow.objects.all()
    

class PlaylistRowModelViewSet(ModelViewSet):

    serializer_class = PlaylistRowModelSerializer

    def get_queryset(self):
        return PlaylistRow.objects.all()
    

class SliderRowModelViewSet(ModelViewSet):

    serializer_class = SliderRowModelSerializer

    def get_queryset(self):
        return SliderRow.objects.all()
