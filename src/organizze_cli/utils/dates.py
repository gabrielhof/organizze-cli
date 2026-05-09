from __future__ import annotations

from datetime import date

from organizze_cli.exceptions import OrganizzeCliError


def parse_date(value: str | None) -> date | None:
    if value is None:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise OrganizzeCliError(f"Invalid date '{value}'. Use YYYY-MM-DD.") from exc
