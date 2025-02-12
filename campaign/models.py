from django.db import models

from base.models import BaseModel, Image


class Campaign(BaseModel):
    perisan_title = models.CharField(max_length=256)
    english_title = models.CharField(max_length=256)
    image = models.ForeignKey(
        Image, on_delete=models.PROTECT, related_name="campaigns"
    )

    def __str__(self):
        return self.title