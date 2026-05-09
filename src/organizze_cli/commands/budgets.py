from __future__ import annotations

import typer

from organizze_cli.commands.helpers import output_from_context
from organizze_cli.console import render
from organizze_cli.services.budgets import BudgetService

app = typer.Typer(help="Read budgets.")


@app.command("list")
def list_budgets(ctx: typer.Context, year: int | None = typer.Option(None, "--year"), month: int | None = typer.Option(None, "--month")) -> None:
    render(BudgetService().list(year, month), output_from_context(ctx))
