from django.db import models

from base.models import BaseContent, BaseModel
from group.models import Group
from tag.models import Tag


class Playlist(BaseContent):
    text = models.TextField(null=True)


class PlaylistTag(BaseModel):
    playlist = models.ForeignKey(
        Playlist, on_delete=models.CASCADE, related_name='tags'
    )
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='playlists')


class PlaylistGroup(BaseModel):
    playlist = models.ForeignKey(
        Playlist, on_delete=models.CASCADE, related_name='groups'
    )
    group = models.ForeignKey(
        Group, on_delete=models.CASCADE, related_name='playlists'
    )