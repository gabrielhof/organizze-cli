from __future__ import annotations

import json
from typing import Any

from rich.console import Console
from rich.table import Table

from organizze_cli.utils.serialization import to_jsonable

console = Console()


def render(data: Any, output: str = "table") -> None:
    jsonable = to_jsonable(data)
    if output == "json":
        console.print(json.dumps(jsonable, indent=2, sort_keys=True))
        return
    if isinstance(jsonable, list):
        _render_list(jsonable)
    elif isinstance(jsonable, dict):
        _render_dict(jsonable)
    elif jsonable is None:
        return
    else:
        console.print(str(jsonable))


def _render_list(rows: list[Any]) -> None:
    if not rows:
        console.print("No results.")
        return
    dict_rows = [row if isinstance(row, dict) else {"value": row} for row in rows]
    columns = _columns(dict_rows)
    table = Table(show_header=True, header_style="bold")
    for column in columns:
        table.add_column(column)
    for row in dict_rows:
        table.add_row(*[_format_cell(row.get(column)) for column in columns])
    console.print(table)


def _render_dict(row: dict[str, Any]) -> None:
    table = Table(show_header=False)
    table.add_column("Key", style="bold")
    table.add_column("Value")
    for key, value in row.items():
        table.add_row(key, _format_cell(value))
    console.print(table)


def _columns(rows: list[dict[str, Any]]) -> list[str]:
    preferred = ["id", "name", "description", "date", "amount_cents", "paid", "type"]
    keys: list[str] = []
    for key in preferred:
        if any(key in row for row in rows):
            keys.append(key)
    for row in rows:
        for key in row:
            if key not in keys and len(keys) < 8:
                keys.append(key)
    return keys


def _format_cell(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, dict | list):
        return json.dumps(value, sort_keys=True)
    return str(value)
