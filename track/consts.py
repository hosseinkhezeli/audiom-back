from django.utils.translation import gettext_lazy as _
from django.db.models import TextChoices


class TrackType(TextChoices):
    MUSIC = 'MUSIC', _('Music')
    EULOGY = 'EULOGY', _('Eulogy')