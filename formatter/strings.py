def slugify(text: str) -> str:
    """
    Convert text into a URL-friendly slug.
    Example: "Hello World!" -> "hello-world"
    """
    import re
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text

def truncate(text: str, length: int, suffix: str = "...") -> str:
    """
    Truncate a string to a maximum length.
    Example: truncate("Hello World", 5) -> "He..."
    """
    if len(text) <= length:
        return text
    if length <= len(suffix):
        return suffix[:length]
    truncated = text[:length - len(suffix)] + suffix
    return truncated[:length]