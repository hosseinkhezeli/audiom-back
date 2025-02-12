from django.db import models

from base.models import BaseModel


class Slider(BaseModel):
    title = models.CharField(max_length=256)