from typing import Any
from asgiref.sync import async_to_sync

from django.core.cache import caches
from django.db.models import QuerySet

from artist.api.v1.serializers import PageRowArtistOutputSerializer
from base.utils import extract_language_specific_content_info
from base.models import BaseContent
from base.api.v1.serializers import CoverOutputSerializer
from page.models import Page, Row
from page.consts import (
    CONTENT_TYPE_TO_ROW_FIELD_MAP,
    ContentType,
    BACK_CONTENT_TYPE_TO_FRONT_COMPONENT_TYPE_MAP,
    ROW_MIXIN_MIDTABLE_NAME_TO_MIXED_ENTITY_COLUMN_MAP,
)
from page.api.v1.serializers import (
    RowValuesOutputSerializer,
    RowOutputSerializer,
    PageBodyOutputSerializer,
    PageOutputSerializer,
)
from tag.consts import TagType


class PageBuilderV1:
    """ "
    A class for building and managing page content with language-specific handling.
    This class provides functionality to construct page content objects with proper
    localization, including handling of titles, descriptions, images and other content
    elements. It supports caching of the built pages for performance optimization.
        language_code (str): The language code for content localization
        page_title (str): The title of the page being built
    Attributes:
        language_code (str): Stores the language code for content localization
        page_title (str): Stores the title of the page being built
    Example:
        ```python
        builder = PageBuilderV1('en', 'home')
        builder.build()  # Builds and caches the page
        ```
    Notes:
        - Uses async_to_sync for handling asynchronous content extraction
        - Integrates with Django's caching framework
        - Supports multiple content types including sliders, playlists, etc.
        - Handles image assets in multiple sizes (small, medium, large)
        - Processes artist information with proper localization
        - Supports row-based content organization
    The builder follows a component-based architecture where content is organized into:
    - Header section
    - Body section (with rows of content)
    - Footer section
    Each content section can contain various types of cards (banner, genre, mood, playlist)
    with associated metadata like images, titles, and descriptions in the specified language.
    """

    def __init__(self, language_code: str, page_title: str):
        self.language_code = language_code
        self.page_title = page_title

    @staticmethod
    def get_cache_key(page_title: str, language_code: str) -> str:
        return f"{language_code}_{page_title}_page"

    @staticmethod
    def synced_extract_language_specific_content_info(
        obj: Any, target_language: str
    ) -> dict[str, Any] | None:
        """
        Synchronously extracts language-specific content information from an object.

        This function is a synchronous wrapper around the asynchronous
        `extract_language_specific_content_info` function.

        Args:
            obj (Any): The object from which to extract language-specific content.
            target_language (str): The target language code to extract content for.

        Returns:
            dict[str, Any] | None: A dictionary containing the language-specific content
                information if found, None otherwise.
        """
        return async_to_sync(extract_language_specific_content_info)(
            obj, target_language
        )

    def get_page(self) -> Page:
        """
        Retrieves the home page from the database.

        Returns:
            Page: The home page object if found, None otherwise.
            The page is retrieved with all related fields loaded via full_page_base_queryset.

        Note:
            This function assumes there is only one page with title "home" in the database.
            It returns the first matching page if multiple exist.
        """

        return (
            Page.custom_objects.full_page_base_queryset()
            .filter(internal_title=self.page_title)
            .first()
        )

    def set_cover(self, content: BaseContent, obj: dict[str, Any]) -> None:
        data = {
            "alt": None,
            "small": None,
            "medium": None,
            "large": None,
        }
        
        if hasattr(content, "image_small"):
            data["small"] = content.image_small.image.url
            data["alt"] = content.image_small.alt
        
        if hasattr(content, "image_medium"):
            data["medium"] = content.image_medium.image.url
            data["alt"] = content.image_medium.alt
        
        if hasattr(content, "image_large"):
            data["large"] = content.image_large.image.url
            data["alt"] = content.image_large.alt
        
        if hasattr(content, "thumbnail"):
            data["thumbnail"] = content.thumbnail.image.url
            data["alt"] = content.thumbnail.alt
        
        serializer_instance = CoverOutputSerializer(data=data)
        serializer_instance.is_valid()
        obj["cover"] = serializer_instance.data

    def set_name(self, content: BaseContent, obj: dict[str, Any]) -> None:
        obj["name"] = None
        language_specific_info = self.synced_extract_language_specific_content_info(
            content.info, self.language_code
        )
        if language_specific_info:
            obj["name"] = language_specific_info.get(
                "name"
            ) or language_specific_info.get("title")

    def set_artists(self, content: BaseContent, obj: dict[str, Any]) -> None:
        obj["artists"] = []
        for track_artist in content.artists.all():
            data = {
                "id": track_artist.artist.id,
                "name": None,
            }
            language_specific_info = self.synced_extract_language_specific_content_info(
                track_artist.artist.info, self.language_code
            )
            if language_specific_info:
                data["name"] = language_specific_info.get(
                    "name"
                ) or language_specific_info.get("title")
            obj["artists"].append(data)

    def build_row_values_object(self, row: Row) -> list[dict[str, Any]]:
        """
        Builds a list of dictionaries containing row values based on the provided Row object.
        The method processes records associated with the row based on its content type,
        extracting and formatting relevant data including id, link, content type, cover,
        name, and artist information.
        Args:
            row (Row): A Row object containing the data to be processed.
        Returns:
            list[dict[str, Any]]: A list of dictionaries containing the processed row values,
            serialized using RowValuesOutputSerializer.
        Examples:
            >>> row = Row(content_type='album')
            >>> builder = RowBuilder()
            >>> values = builder.build_row_values_object(row)
            >>> print(values)
            [{'id': 1, 'content_type': 'album', 'name': 'Album Name', ...}]
        """

        data = []
        for record in getattr(
            row, CONTENT_TYPE_TO_ROW_FIELD_MAP[row.content_type]
        ).all():
            related_content = getattr(record, ROW_MIXIN_MIDTABLE_NAME_TO_MIXED_ENTITY_COLUMN_MAP[CONTENT_TYPE_TO_ROW_FIELD_MAP[row.content_type]])
            obj = {}
            if hasattr(related_content, "id"):
                obj["id"] = related_content.id
            if hasattr(related_content, "link"):
                obj["link"] = related_content.link
            obj["content_type"] = row.content_type
            self.set_cover(related_content, obj)
            self.set_name(related_content, obj)
            self.set_artists(related_content, obj)
            data.append(obj)
        serializer_instance = RowValuesOutputSerializer(data=data, many=True)
        serializer_instance.is_valid()
        return serializer_instance.data

    def build_row_object(self, rows: QuerySet[Row]) -> list[dict[str, Any]]:
        """
        Builds a list of row objects from a QuerySet of Row instances.

        This method processes each row in the QuerySet and creates a structured dictionary
        containing row information including title, description, card type, component type,
        and values. It also handles language-specific content.

        Args:
            rows (QuerySet[Row]): A Django QuerySet containing Row model instances.

        Returns:
            list[dict[str, Any]]: A serialized list of dictionaries containing processed row data.
            Each dictionary includes:
                - title (str|None): The row title in the specified language
                - description (str|None): The row description in the specified language
                - card_type (str): The type of the frontend render card
                - component_type (str): Mapped front-end component type
                - values (Dict): Processed row values from build_row_values_object method

        Note:
            The method uses RowOutputSerializer for final data validation and serialization.
        """

        data = []
        for row in rows:
            obj = {
                "title": None,
                "description": None,
                "card_type": row.card_type,
                "component_type": BACK_CONTENT_TYPE_TO_FRONT_COMPONENT_TYPE_MAP[
                    row.content_type
                ],
                "values": self.build_row_values_object(row),
            }
            language_specific_row_info = (
                self.synced_extract_language_specific_content_info(
                    row.info, self.language_code
                )
            )
            if language_specific_row_info:
                obj["title"] = language_specific_row_info.get("title")
                obj["description"] = language_specific_row_info.get("description")
            data.append(obj)
        serializer_instance = RowOutputSerializer(data=data, many=True)
        serializer_instance.is_valid()
        return serializer_instance.data

    def build_page_body_object(self, page: Page) -> dict[str, Any]:
        """
        Constructs a serialized page body object from a Page instance.

        This method takes a Page instance and builds a dictionary containing rows data,
        which is then validated and serialized using PageBodySerializer.

        Args:
            page (Page): The Page instance to build the body object from.

        Returns:
            dict: The serialized and validated page body data containing rows information.

        Raises:
            ValidationError: If the data fails serializer validation.
        """

        data = {
            "rows": self.build_row_object(page.rows.all()),
        }
        serializer_instance = PageBodyOutputSerializer(data=data)
        serializer_instance.is_valid()
        return serializer_instance.data

    def build(self, return_result: bool = False) -> dict[str, Any] | None:
        """
        Builds and caches the page data.

        This method constructs a page data dictionary containing body, footer and header sections,
        validates it through PageOutputSerializer, and stores the result in the default cache
        under the 'homepage' key.

        Returns:
            None

        Raises:
            ValidationError: If the page data fails validation in PageOutputSerializer
        """

        default_cache = caches["default"]
        page = self.get_page()
        if not page: 
            return None
        data = {
            "body": self.build_page_body_object(page),
            "footer": {},
            "header": {},
        }
        serializer_instance = PageOutputSerializer(data=data)
        serializer_instance.is_valid()
        page_data = serializer_instance.data
        default_cache.set(self.get_cache_key(self.page_title, self.language_code), page_data)
        if return_result:
            return page_data
