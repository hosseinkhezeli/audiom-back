from adrf.serializers import Serializer
from rest_framework import serializers

from artist.models import Artist
from base.api.v1.serializers import BaseOutputSerializer


class PageRowArtistOutputSerializer(BaseOutputSerializer):
    name = serializers.CharField(max_length=64)
    id = serializers.IntegerField()