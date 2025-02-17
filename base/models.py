from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        'users.User',
        on_delete=models.PROTECT,
        null=True,
        related_name='%(class)s_created_by'
    )
    updated_by = models.ForeignKey(
        'users.User',
        on_delete=models.PROTECT,
        null=True,
        related_name='%(class)s_updated_by'
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True


class Image(BaseModel):
    image = models.ImageField(upload_to='images/')
    height = models.IntegerField()
    width = models.IntegerField()
    alt = models.CharField(max_length=256, blank=True, null=True)

    def __str__(self):
        return self.description
    

class BaseContent(BaseModel):
    info = models.JSONField()
    owner = models.ForeignKey(
        'subsystem.Subsystem', on_delete=models.PROTECT, related_name='contents'
    )
    is_draft = models.BooleanField(default=True)
    like_counts = models.IntegerField(default=0)
    play_counts = models.IntegerField(default=0)
    image_small = models.ForeignKey(
        'base.Image',
        on_delete=models.PROTECT,
        related_name='%(class)s_contents_small',
        null=True
    )
    image_medium = models.ForeignKey(
        'base.Image',
        on_delete=models.PROTECT,
        related_name='%(class)s_contents_medium',
        null=True
    )
    image_large = models.ForeignKey(
        'base.Image',
        on_delete=models.PROTECT,
        related_name='%(class)s_contents_large',
        null=True
    )
    thumbnail = models.ForeignKey(
        'base.Image',
        on_delete=models.PROTECT,
        related_name='%(class)s_contents_thumbnail',
        null=True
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


class SupportedLanguages(models.Model):
    language_code = models.CharField(max_length=8)
    order = models.FloatField(unique=True)