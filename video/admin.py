from django.contrib import admin

from video.models import Video, ArtistVideo, VideoTag


admin.register(Video)
admin.register(ArtistVideo)
admin.register(VideoTag)
