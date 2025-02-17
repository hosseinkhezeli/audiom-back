from adrf.serializers import Serializer
from rest_framework import serializers

from artist.api.v1.serializers import PageRowArtistoutputSerializer
from base.api.v1.serializers import CoverOutputSerializer


class RowValuesOutputSerializer(Serializer):
    id = serializers.IntegerField()
    link = serializers.CharField(max_length=1024, required=False)
    cover = CoverOutputSerializer(required=False)
    content_type = serializers.CharField(max_length=32, required=False)
    name = serializers.CharField(max_length=32, required=False)
    artists = PageRowArtistoutputSerializer(many=True, required=False)


class RowOutputSerializer(Serializer):
    title = serializers.CharField(max_length=255)
    card_type = serializers.CharField(max_length=64)
    component_type = serializers.CharField(max_length=64)
    values = RowValuesOutputSerializer(many=True)


class PageBodySerializer(Serializer):
    rows = RowOutputSerializer(many=True)


class PageHeaderSerializer(Serializer):
    ...


class PageFooterSerializer(Serializer):
    ...


class PageOutputSerializer(Serializer):
    body = PageBodySerializer(read_only=True)
    header = PageHeaderSerializer(read_only=True)
    footer = PageFooterSerializer(read_only=True)


class PageInputSerializer(Serializer):
    title = serializers.CharField(max_length=255)
    header = PageHeaderSerializer()
    footer = PageFooterSerializer()