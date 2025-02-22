from django.db.models import TextChoices
from django.utils.translation import gettext_lazy as _


class AlbumType(TextChoices):
    MUSIC = 'music', _("Music")
    EULOGY = 'eulogy', _('Eulogy')