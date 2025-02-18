from django.db.models import TextChoices
from django.utils.translation import gettext_lazy as _


class ContentType(TextChoices):
    TRACK = 'track', _('Track')
    VIDEO = 'video', _('Video')
    ARTIST = 'artitst', _('Artist')
    ALBUM = 'album', _('Album')
    PLAYLIST = 'playlist', _('Playlist')
    SLIDER = 'slider', _('Slider')


class FrontCardType(TextChoices):
    ...


CONTENT_TYPE_TO_ROW_FIELD_MAP = {
    ContentType.TRACK: 'tracks',
    ContentType.VIDEO: 'videos',
    ContentType.ARTIST: 'artists',
    ContentType.ALBUM: 'albums',
    ContentType.PLAYLIST: 'playlists',
    ContentType.SLIDER: 'sliders',
}


BACK_CONTENT_TYPE_TO_FRONT_COMPONENT_TYPE_MAP = {
    ContentType.TRACK: 'list',
    ContentType.VIDEO: 'list',
    ContentType.ARTIST: 'list',
    ContentType.ALBUM: 'list',
    ContentType.PLAYLIST: 'list',
    ContentType.SLIDER: 'slider',
}