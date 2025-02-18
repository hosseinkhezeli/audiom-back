from django.contrib import admin

from base.models import SupportedLanguages, Image


admin.register(SupportedLanguages)
admin.register(Image)