from audiom_core.celery import app
from page.utils import PageBuilderV1
from base.models import SupportedLanguages


@app.task
def build_homepage_v1():
    for language in SupportedLanguages.objects.all():
        builder = PageBuilderV1(
            language_code=language.language_code, page_title="home"
        )
        builder.build()
