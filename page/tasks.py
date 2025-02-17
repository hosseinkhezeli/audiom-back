from audiom_core.celery import app
from page.utils import HomePageBuilderV1


@app.task
def build_homepage_v1():
    builder = HomePageBuilderV1()