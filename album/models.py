from django.db import models

from base.models import BaseContent, BaseModel
from album.consts import AlbumType


class Album(BaseContent):
    album_type = models.CharField(max_length=256, choices=AlbumType.choices)
    is_comming_soon = models.BooleanField(default=False)