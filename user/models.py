from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator

from base.models import BaseModel, Image
from subsystem.models import Subsystem


class User(AbstractUser, BaseModel):
    mobile = models.CharField(
        max_length=11, unique=True, validators=[MinLengthValidator(11)],
    )
    firebase_token = models.CharField(
        max_length=256, blank=True, null=True, unique=True
    )
    ad_id = models.CharField(max_length=256, blank=True, null=True, unique=True)
    avatar = models.ForeignKey(
        Image, on_delete=models.PROTECT, related_name='users_avatar', null=True
    )
    subsystem = models.ForeignKey(Subsystem, on_delete=models.PROTECT, null=True)
    id_in_subsystem = models.CharField(
        max_length=256, blank=True, null=True, unique=True
    )
