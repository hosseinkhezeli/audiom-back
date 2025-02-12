from django.db import models

from base.models import BaseModel


class Subsystem(BaseModel):
    name = models.CharField(max_length=256)

    def __str__(self):
        return self.name