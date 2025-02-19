from django.contrib import admin

from base.models import SupportedLanguages, Image


admin.site.register(SupportedLanguages)
admin.site.register(Image)