from django.db import models

from base.models import BaseContent, BaseModel
from group.models import Group
from tag.models import Tag


class Playlist(BaseContent):
    text = models.TextField(null=True)
    groups = models.ManyToManyField(
        Group, through="PlaylistGroup"
    )
    tags = models.ManyToManyField(
        Tag, through="PlaylistTag"
    )
    tracks = models.ManyToManyField(
        'track.Track', through="track.TrackPlaylist"
    )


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