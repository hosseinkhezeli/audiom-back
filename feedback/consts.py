from django.db.models import TextChoices
from django.utils.translation import gettext_lazy as _


class FeedbackType(TextChoices):
    CRITISISMS = "CRITISISMS", _("Critisism")
    SUGGESTIONS = "SUGGESTIONS", _("Suggestions")