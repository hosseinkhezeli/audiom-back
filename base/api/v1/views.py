from adrf.viewsets import ModelViewSet

from base.models import Image
from base.api.v1.serializers import ImageModelSerializer


class ImageModelViewSet(ModelViewSet):

    serializer_class = ImageModelSerializer

    def get_queryset(self):
        return Image.objects.all()
