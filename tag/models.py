from django.db import models

from base.models import BaseModel
from tag.consts import TagType


class Tag(BaseModel):
    info = models.JSONField()
    tag_type = models.CharField(max_length=256, choices=TagType.choices)

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['info', 'tag_type'], name='unique_info_tag_type'
            ),
        )