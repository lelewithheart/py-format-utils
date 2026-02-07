def format_number(n: float, sep: str = ",") -> str:
    """
    Format a number with thousands separators.
    Example: 1234567 -> "1,234,567"
    """
    num_str = str(n)
    if '.' in num_str:
        integer, decimal = num_str.split('.')
    else:
        integer, decimal = num_str, None
    parts = []
    while integer:
        parts.append(integer[-3:])
        integer = integer[:-3]
    result = sep.join(reversed(parts))
    if decimal:
        result += '.' + decimal
    return result