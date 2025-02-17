from adrf.serializers import Serializer
from rest_framework import serializers

from artist.models import Artist


class PageRowArtistoutputSerializer(Serializer):
    name = serializers.CharField(64)
    id = serializers.IntegerField()