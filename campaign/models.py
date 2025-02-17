from django.db import models

from base.models import BaseModel, Image
from playlist.models import Playlist


class Campaign(BaseModel):
    info = models.JSONField()
    image = models.ForeignKey(
        Image, on_delete=models.PROTECT, related_name="campaigns"
    )
    playlists = models.ManyToManyField(
        Playlist, through="CampaignPlaylist"
    )

    def __str__(self):
        return self.title


class CampaignPlaylist(BaseModel):
    campaign = models.ForeignKey(
        Campaign, on_delete=models.CASCADE, related_name="playlists"
    )
    playlist = models.ForeignKey(
        Playlist, on_delete=models.CASCADE, related_name="campaigns"
    )