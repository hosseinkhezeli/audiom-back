from typing import Any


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
    
    for language_specific_info in obj.info["language_specific_info"]:
        if language_specific_info['language'] == target_language:
            return language_specific_info
    return None
