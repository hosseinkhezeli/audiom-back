from django.db import models

from artist.models import Artist
from base.models import BaseContent, BaseModel
from tag.models import Tag


class Video(BaseContent):
    persian_name = models.CharField(max_length=256)
    english_name = models.CharField(max_length=256)
    source_link = models.URLField(null=True)
    vod_link = models.URLField()
    mp4_link = models.URLField(null=True)
    redirect_link = models.URLField(null=True)
    duration_in_seconds = models.IntegerField(null=True)


class ArtistVideo(BaseModel):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    video = models.ForeignKey(Video, on_delete=models.CASCADE)


class VideoTag(BaseModel):
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='tags')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='videos')