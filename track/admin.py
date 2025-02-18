from django.contrib import admin

from track.models import (
    Track,
    TrackTag,
    TrackArtist,
    RelatedTrack,
    TrackPlaylist,
)


admin.register(Track)
admin.register(TrackTag)
admin.register(TrackArtist)
admin.register(RelatedTrack)
admin.register(TrackPlaylist)
