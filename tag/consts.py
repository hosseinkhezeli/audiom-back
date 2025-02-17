from django.utils.translation import gettext_lazy as _
from django.db.models import TextChoices


class TagType(TextChoices):
    GENRE = 'GENRE', _('Genre')
    GENERAL = 'GENERAL', _('General')
    MOOD = 'MOOD', _("Mood")