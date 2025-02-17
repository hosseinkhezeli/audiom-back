from django.db import models

from base.models import BaseModel


class Group(BaseModel):
    title = models.CharField(max_length=256)