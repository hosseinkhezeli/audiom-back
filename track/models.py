from django.db import models

from base.models import BaseContent, BaseModel
from track.consts import TrackType
from album.models import Album
from tag.models import Tag
from artist.models import Artist
from playlist.models import Playlist


class Track(BaseContent):
    track_type = models.CharField(max_length=256, choices=TrackType.choices)
    album = models.ForeignKey(
        Album, on_delete=models.PROTECT, related_name='tracks', null=True
    )
    track_128kb_url = models.URLField(null=True)
    track_320kb_url = models.URLField(null=True)
    duration_in_seconds = models.IntegerField(null=True)
    is_remix = models.BooleanField(default=False)
    source = models.CharField(max_length=256, null=True)
    source_id = models.CharField(max_length=256, null=True)
    lyrics = models.TextField(null=True)
    is_comming_soon = models.BooleanField(default=False)
    is_duplicate = models.BooleanField(default=False)
    redirect_link = models.URLField(null=True)
    tags = models.ManyToManyField(Tag, through="TrackTag")
    artists = models.ManyToManyField(Artist, through="TrackArtist")
    playlists = models.ManyToManyField(Playlist, through="TrackPlaylist")


class TrackTag(BaseModel):
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name='tags')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='tracks')


class TrackArtist(BaseModel):
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name='artists')
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='tracks')


class RelatedTrack(BaseModel):
    source = models.ForeignKey(
        Track, on_delete=models.CASCADE, related_name='related_tracks_source'
    )
    destination = models.ForeignKey(
        Track, on_delete=models.CASCADE, related_name='related_tracks_destination'
    )
    is_refrence = models.BooleanField(default=False)


class TrackPlaylist(BaseModel):
    track = models.ForeignKey(
        Track, on_delete=models.CASCADE, related_name='playlists'
    )
    playlist = models.ForeignKey(
        Playlist, on_delete=models.CASCADE, related_name='tracks'
    )