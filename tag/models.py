from django.db import models

from base.models import BaseModel
from tag.consts import TagType


class Tag(BaseModel):
    persian_name = models.CharField(max_length=256)
    english_name = models.CharField(max_length=256)
    tag_type = models.CharField(max_length=256, choices=TagType.choices)

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['persian_name', 'tag_type'], name='unique_persian_name_tag_type'
            ),
            models.UniqueConstraint(
                fields=['english_name', 'tag_type'], name='unique_english_name_tag_type'
            ),
        )