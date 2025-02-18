from django.contrib import admin

from artist.models import Artist, ArtistAlbum


admin.site.register(Artist)
admin.site.register(ArtistAlbum)
