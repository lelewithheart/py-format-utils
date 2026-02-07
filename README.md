# Formatting Library for Python

[![PyPI version](https://img.shields.io/pypi/v/format-utils.svg)](https://pypi.org/project/format-utils/)

A lightweight Python package for formatting numbers, strings, time, and bytes. Includes utilities for thousands separators, string truncation, slug creation, human-readable durations, timestamps, and byte size formatting. Easy to use, well-tested, and installable via pip.

## Installation

Install from PyPI:

```
pip install format-utils
```

## Usage

Import the desired functions from the `formatter` package:

```python
from formatter import format_number, truncate, slugify, format_seconds, format_timestamp, format_bytes
```

### Functions

#### Numbers
- `format_number(n: float, sep: str = ",") -> str`
  - Formats a number with thousands separators.
  - Example: `format_number(1234567)` → `'1,234,567'`
  - Example: `format_number(1234567.89)` → `'1,234,567.89'`

#### Strings
- `truncate(text: str, length: int, suffix: str = "...") -> str`
  - Truncates a string to a maximum length, appending a suffix if needed.
  - Example: `truncate("Hello World", 5)` → `'He...'`
- `slugify(text: str) -> str`
  - Converts text into a URL-friendly slug.
  - Example: `slugify("Hello World!")` → `'hello-world'`

#### Time
- `format_seconds(seconds: float) -> str`
  - Converts seconds into a human-readable duration, always showing hours, minutes, and seconds.
  - Example: `format_seconds(3661)` → `'1h 1m 1s'`
  - Example: `format_seconds(60)` → `'0h 1m 0s'`
- `format_timestamp(dt) -> str`
  - Formats a datetime object into a standard string.
  - Example: `format_timestamp(datetime(2026, 2, 7, 0, 13))` → `'2026-02-07 00:13'`

#### Bytes
- `format_bytes(n: int, decimals: int = 2) -> str`
  - Converts a byte count into a human-readable string.
  - Example: `format_bytes(1536000)` → `'1.46 MB'`

## Contributing

Contributions are welcome! Please open issues or pull requests on GitHub.

## License

MIT License
