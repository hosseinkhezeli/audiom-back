from django.db import models

from base.models import BaseModel, Image


class Banner(BaseModel):
    title = models.CharField(max_length=256)
    image = models.ForeignKey(Image, on_delete=models.PROTECT, related_name="banners")
    link = models.URLField()
    order = models.FloatField(default=0)

    def __str__(self):
        return self.title