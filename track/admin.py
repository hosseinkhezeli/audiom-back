from django.contrib import admin

from track.models import (
    Track,
    TrackTag,
    TrackArtist,
    RelatedTrack,
    TrackPlaylist,
)


admin.site.register(Track)
admin.site.register(TrackTag)
admin.site.register(TrackArtist)
admin.site.register(RelatedTrack)
admin.site.register(TrackPlaylist)
