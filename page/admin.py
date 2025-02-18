from django.contrib import admin

from page.models import (
    Page,
    Row,
    TrackRow,
    VideoRow,
    ArtistRow,
    AlbumRow,
    PlaylistRow,
    SliderRow,
)


admin.register(Page)
admin.register(Row)
admin.register(TrackRow)
admin.register(VideoRow)
admin.register(ArtistRow)
admin.register(AlbumRow)
admin.register(PlaylistRow)
admin.register(SliderRow)
