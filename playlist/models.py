from django.db import models

from base.models import BaseContent, BaseModel
from tag.models import Tag


class Playlist(BaseContent):
    persian_name = models.CharField(max_length=256)
    english_name = models.CharField(max_length=256)
    text = models.TextField(null=True)


class PlaylistTag(BaseModel):
    playlist = models.ForeignKey(
        Playlist, on_delete=models.CASCADE, related_name='tags'
    )
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='playlists')