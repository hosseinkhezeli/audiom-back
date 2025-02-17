from django.db import models

from base.models import BaseModel
from banner.models import Banner


class Slider(BaseModel):
    title = models.CharField(max_length=256)
    banners = models.ManyToManyField(
        Banner, through="SliderBanner"
    )


class SliderBanner(BaseModel):
    slider = models.ForeignKey(
        Slider, on_delete=models.CASCADE, related_name="banners"
    )
    banner = models.ForeignKey(
        Banner, on_delete=models.CASCADE, related_name="sliders"
    )
    order = models.FloatField(default=0)