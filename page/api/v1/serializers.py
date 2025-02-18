from adrf.serializers import ModelSerializer
from rest_framework import serializers

from artist.api.v1.serializers import PageRowArtistOutputSerializer
from base.api.v1.serializers import BaseOutputSerializer, CoverOutputSerializer
from page.models import (
    Page, 
    Row,
    TrackRow,
    VideoRow,
    ArtistRow,
    AlbumRow,
    PlaylistRow,
    SliderRow,
)


class RowValuesOutputSerializer(BaseOutputSerializer):
    id = serializers.IntegerField()
    link = serializers.CharField(max_length=1024, required=False)
    cover = CoverOutputSerializer(required=False)
    content_type = serializers.CharField(max_length=32, required=False)
    name = serializers.CharField(max_length=32, required=False)
    artists = PageRowArtistOutputSerializer(many=True, required=False)


class RowOutputSerializer(BaseOutputSerializer):
    title = serializers.CharField(max_length=255)
    card_type = serializers.CharField(max_length=64)
    component_type = serializers.CharField(max_length=64)
    values = RowValuesOutputSerializer(many=True)


class PageBodyOutputSerializer(BaseOutputSerializer):
    rows = RowOutputSerializer(many=True)


class PageHeaderOutputSerializer(BaseOutputSerializer): ...


class PageFooterOutputSerializer(BaseOutputSerializer): ...


class PageOutputSerializer(BaseOutputSerializer):
    body = PageBodyOutputSerializer(read_only=True)
    header = PageHeaderOutputSerializer(read_only=True)
    footer = PageFooterOutputSerializer(read_only=True)


class PageModelSerializer(ModelSerializer):
    
    class Meta:
        model = Page
        fields = "__all__"


class RowModelSerializer(ModelSerializer):
    
    class Meta:
        model = Row
        fields = "__all__"


class TrackRowModelSerializer(ModelSerializer):
    
    class Meta:
        model = TrackRow
        fields = "__all__"


class VideoRowModelSerializer(ModelSerializer):
    
    class Meta:
        model = VideoRow
        fields = "__all__"


class ArtistRowModelSerializer(ModelSerializer):
    
    class Meta:
        model = ArtistRow
        fields = "__all__"


class AlbumRowModelSerializer(ModelSerializer):
    
    class Meta:
        model = AlbumRow
        fields = "__all__"


class PlaylistRowModelSerializer(ModelSerializer):
    
    class Meta:
        model = PlaylistRow
        fields = "__all__"


class SliderRowModelSerializer(ModelSerializer):
    
    class Meta:
        model = SliderRow
        fields = "__all__"
