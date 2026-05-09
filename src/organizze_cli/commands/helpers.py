from __future__ import annotations

import typer

PERIODICITIES = ("monthly", "yearly", "weekly", "biweekly", "bimonthly", "trimonthly")


def choose_enum(explicit: str | None, flags: dict[str, bool], option_name: str) -> str | None:
    selected = [name for name, enabled in flags.items() if enabled]
    if explicit:
        return explicit
    if len(selected) > 1:
        raise typer.BadParameter(f"Use only one {option_name} convenience flag.")
    return selected[0] if selected else None


def output_from_context(ctx: typer.Context) -> str:
    return (ctx.obj or {}).get("output", "table")
