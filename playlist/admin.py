from django.contrib import admin

from playlist.models import Playlist, PlaylistGroup, PlaylistTag


admin.site.register(Playlist)
admin.site.register(PlaylistGroup)
admin.site.register(PlaylistTag)
