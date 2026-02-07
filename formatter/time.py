import math;

def format_seconds(seconds: float) -> str:
    """
    Convert seconds into a human-readable duration.
    Example: 3661 -> "1h 1m 1s"
    """
    hours = math.floor(seconds // 3600)
    minutes = math.floor((seconds % 3600) // 60)
    secs = math.floor(seconds % 60)
    return f"{hours}h {minutes}m {secs}s"


def format_timestamp(dt) -> str:
    """
    Format a datetime object into a standard string.
    Example: datetime(2026, 2, 7, 0, 13) -> "2026-02-07 00:13"
    """
    return dt.strftime('%Y-%m-%d %H:%M')