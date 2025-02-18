from typing import Any

from base.models import BaseContent


async def extract_language_specific_content_info(obj: Any, target_language: str) -> dict[str, Any] | None:
    """
    Asynchronously extracts language-specific content information from an object.

    This function searches through the 'info' attribute of the provided object for a dictionary
    containing information in the specified target language.

    Args:
        obj (Any): An object containing a list of language-specific information dictionaries
                   in its 'info' attribute.
        target_language (str): The language code to search for in the content information.

    Returns:
        dict[str, Any] | None: The dictionary containing the language-specific information if found,
                              None if no matching language entry is found.

    Example:
        >>> content = SomeObject()
        >>> content.info = [
        ...     {"language": "en", "title": "Hello"},
        ...     {"language": "es", "title": "Hola"}
        ... ]
        >>> await extract_language_specific_content_info(content, "es")
        {"language": "es", "title": "Hola"}
    """
    
    for language_traslated_info in obj.info:
        if language_traslated_info['language'] == target_language:
            return language_traslated_info
    return None
