from __future__ import annotations


def cents_to_display(value: int | None) -> str:
    if value is None:
        return ""
    sign = "-" if value < 0 else ""
    absolute = abs(value)
    return f"{sign}{absolute // 100}.{absolute % 100:02d}"
