from django.db.models import TextChoices
from django.utils.translation import gettext_lazy as _


class ContentType(TextChoices):
    TRACK = 'track', _('Track')
    VIDEO = 'video', _('Video')
    ARTIST = 'artitst', _('Artist')
    ALBUM = 'album', _('Album')
    PLAYLIST = 'playlist', _('Playlist')
    SLIDER = 'slider', _('Slider')
    BANNER = 'banner', _('Banner')


class FrontCardType(TextChoices):
    SIMPLE_BANNER = 'simple_banner', _('Simple Banner')
    SIMPLE_PLAYLIST = 'simple_playlist', _('Simple Playlist')
    SIMPLE_TRACK = 'simple_track', _('Simple Track')
    ARTIST_PLAYLIST = 'artist_playlist', _('Artist Playlist')
    DETAILED_PLAYLIST = 'detailed_playlist', _('Detailed Playlist')
    SIMPLE_VIDEO = 'simple_video', _('Simple Video')
    SIMPLE_ARTIST = 'simple_artist', _('Simple Artist')
    SIMPLE_ALBUM = 'simple_album', _('Simple Album')


CONTENT_TYPE_TO_ROW_FIELD_MAP = {
    ContentType.TRACK: 'tracks',
    ContentType.VIDEO: 'videos',
    ContentType.ARTIST: 'artists',
    ContentType.ALBUM: 'albums',
    ContentType.PLAYLIST: 'playlists',
    ContentType.SLIDER: 'sliders',
}


ROW_MIXIN_MIDTABLE_NAME_TO_MIXED_ENTITY_COLUMN_MAP = {
    "tracks": "track",
    "videos": "video",
    "artists": "artist",
    "albums": "album",
    "playlists": "playlist",
    "sliders": "slider",
}


BACK_CONTENT_TYPE_TO_FRONT_COMPONENT_TYPE_MAP = {
    ContentType.TRACK: 'list',
    ContentType.VIDEO: 'list',
    ContentType.ARTIST: 'list',
    ContentType.ALBUM: 'list',
    ContentType.PLAYLIST: 'list',
    ContentType.SLIDER: 'slider',
}