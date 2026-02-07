def format_bytes(n: int, decimals: int = 2) -> str:
    """
    Convert a byte count into a human-readable string.
    Example: 1536000 -> "1.54 MB"
    """
    if n < 0:
        raise ValueError("Byte count cannot be negative")
    units = ['B', 'KB', 'MB', 'GB', 'TB', 'PB']
    i = 0
    value = float(n)
    while value >= 1024 and i < len(units) - 1:
        value /= 1024
        i += 1
    return f"{value:.{decimals}f} {units[i]}"