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


admin.site.register(Page)
admin.site.register(Row)
admin.site.register(TrackRow)
admin.site.register(VideoRow)
admin.site.register(ArtistRow)
admin.site.register(AlbumRow)
admin.site.register(PlaylistRow)
admin.site.register(SliderRow)
