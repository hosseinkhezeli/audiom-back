from asgiref.sync import async_to_sync

from django.db import models
from django.conf import settings

from base.utils import extract_language_specific_content_info


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        "user.User",
        on_delete=models.PROTECT,
        null=True,
        related_name="%(class)s_created_by",
    )
    updated_by = models.ForeignKey(
        "user.User",
        on_delete=models.PROTECT,
        null=True,
        related_name="%(class)s_updated_by",
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def __str__(self):
        if hasattr(self, "info"):
            default_language_info = async_to_sync(
                extract_language_specific_content_info
            )(self.info, settings.DEFAULT_CONTENT_LANGUAGE)
            if default_language_info:
                return default_language_info.get("title") or default_language_info.get(
                    "name"
                )
            return ""
        elif hasattr(self, "name"):
            return self.name
        elif hasattr(self, "title"):
            return self.title
        return ""


class Image(BaseModel):
    image = models.ImageField(upload_to="images/")
    height = models.IntegerField()
    width = models.IntegerField()
    alt = models.CharField(max_length=256, blank=True, null=True)

    def __str__(self):
        return self.alt


class BaseContent(BaseModel):
    info = models.JSONField()
    owner = models.ForeignKey(
        "subsystem.Subsystem", on_delete=models.PROTECT, related_name="%(class)s_contents"
    )
    is_draft = models.BooleanField(default=True)
    like_counts = models.IntegerField(default=0)
    play_counts = models.IntegerField(default=0)
    image_small = models.ForeignKey(
        "base.Image",
        on_delete=models.PROTECT,
        related_name="%(class)s_contents_small",
        null=True,
    )
    image_medium = models.ForeignKey(
        "base.Image",
        on_delete=models.PROTECT,
        related_name="%(class)s_contents_medium",
        null=True,
    )
    image_large = models.ForeignKey(
        "base.Image",
        on_delete=models.PROTECT,
        related_name="%(class)s_contents_large",
        null=True,
    )
    thumbnail = models.ForeignKey(
        "base.Image",
        on_delete=models.PROTECT,
        related_name="%(class)s_contents_thumbnail",
        null=True,
    )
    content_publish_datetime = models.DateTimeField(null=True)
    system_publish_datetime = models.DateTimeField(null=True)
    canonical = models.CharField(max_length=256, blank=True, null=True)
    meta_title = models.CharField(max_length=256, blank=True, null=True)
    meta_description = models.TextField(blank=True, null=True)
    robots = models.CharField(max_length=256, blank=True, null=True)
    index = models.BooleanField(default=False)

    class Meta:
        abstract = True


class SupportedLanguages(BaseModel):
    language_code = models.CharField(max_length=8)
    order = models.FloatField(unique=True)

    def __str__(self):
        return self.language_code