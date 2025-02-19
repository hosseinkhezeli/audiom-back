from django.contrib import admin

from video.models import Video, ArtistVideo, VideoTag


admin.site.register(Video)
admin.site.register(ArtistVideo)
admin.site.register(VideoTag)
