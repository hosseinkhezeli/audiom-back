from django.db import models

from base.models import BaseContent, BaseModel
from album.models import Album


class Artist(BaseContent):
    bio = models.TextField(null=True)
    is_shown = models.BooleanField(default=False)
    albums = models.ManyToManyField(
        Album, through="ArtistAlbum"
    )


class ArtistAlbum(BaseModel):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='albums')
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='artists')
