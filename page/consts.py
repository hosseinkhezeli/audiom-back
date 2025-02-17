from django.db.models import TextChoices
from django.utils.translation import gettext_lazy as _


class ContentTypeChoices(TextChoices):
    TRACK = 'TRACK', _('Track')
    VIDEO = 'VIDEO', _('Video')
    ARTIST = 'ARTIST', _('Artist')
    ALBUM = 'ALBUM', _('Album')
    PLAYLIST = 'PLAYLIST', _('Playlist')
    SLIDER = 'SLIDER', _('Slider')


CONTENT_TYPE_TO_ROW_FIELD_MAP = {
    ContentTypeChoices.TRACK: 'tracks',
    ContentTypeChoices.VIDEO: 'videos',
    ContentTypeChoices.ARTIST: 'artists',
    ContentTypeChoices.ALBUM: 'albums',
    ContentTypeChoices.PLAYLIST: 'playlists',
    ContentTypeChoices.SLIDER: 'sliders',
}


BACK_CONTENT_TYPE_TO_FRONT_COMPONENT_TYPE_MAP = {
    ContentTypeChoices.TRACK: 'list',
    ContentTypeChoices.VIDEO: 'list',
    ContentTypeChoices.ARTIST: 'list',
    ContentTypeChoices.ALBUM: 'list',
    ContentTypeChoices.PLAYLIST: 'list',
    ContentTypeChoices.SLIDER: 'slider',
}