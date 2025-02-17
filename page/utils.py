from django.core.cache import caches

from page.models import Page, Row
from page.consts import CONTENT_TYPE_TO_ROW_FIELD_MAP
from page.api.v1.serializers import (
    RowValuesOutputSerializer,
    RowOutputSerializer,
    PageBodySerializer,
    PageOutputSerializer,
)


class HomePageBuilderV1:

    def __init__(self, language_code: str):
        self.language_code = language_code

    def run(self):
        default_cache = caches['default']
        
        page = get_queryset()
        data = {
            "body": {},
            "footer": {},
            "header": {},
        }
        default_cache.set("homepage", data)


def get_queryset() -> Page:
    return Page.custom_objects.full_page_base_queryset().filter(title="home").first()


def build_row_values_object_v1(row: Row):
    data = []
    for record in getattr(row, CONTENT_TYPE_TO_ROW_FIELD_MAP[row.content_type]).all():
        obj = {}
        if hasattr(record, "id"):
            obj["id"] = record.id
        if hasattr(record, "link"):
            obj["link"] = record.link
        if 
    

def build_row_object_v1(row: Row):
    serialized_row = RowOutputSerializer(
        instance=row,
        context={"request": None},
    )