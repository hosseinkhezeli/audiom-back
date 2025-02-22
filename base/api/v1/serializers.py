from adrf.serializers import Serializer, ModelSerializer
from rest_framework import serializers

from base.models import Image


class BaseOutputSerializer(Serializer):

    def validate(self, data):
        """
        because we only use this serializer for output, we don't need to 
        validate the data but since we may have passed the data keyword instead of
        the instance keyword, we need to run is_valid before accessing the data 
        attribute and if validation is not overridden it will add some overhead
        to the code
        """
        return data


class CoverOutputSerializer(BaseOutputSerializer):
    alt = serializers.CharField(max_length=1024, allow_null=True)
    thumbnail = serializers.FileField(allow_null=True)
    small = serializers.FileField(allow_null=True)
    medium = serializers.FileField(allow_null=True)
    large = serializers.FileField(allow_null=True)


class ImageModelSerializer(ModelSerializer):
    
    class Meta:
        model = Image
        fields = "__all__"