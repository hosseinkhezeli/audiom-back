from django.db import models

from base.models import BaseContent, BaseModel


class Album(BaseContent):
    album_type = models.CharField(max_length=256)
    persian_name = models.CharField(max_length=256)
    english_name = models.CharField(max_length=256)
    publish_datetime = models.DateTimeField()
    is_comming_soon = models.BooleanField(default=False)