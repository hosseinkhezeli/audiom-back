from adrf.serializers import Serializer
from rest_framework import serializers


class CoverOutputSerializer(Serializer):
    alt = serializers.CharField(max_length=1024, allow_null=True)
    thumbnail = serializers.URLField(allow_null=True)
    small = serializers.URLField(allow_null=True)
    medium = serializers.URLField(allow_null=True)
    large = serializers.URLField(allow_null=True)
