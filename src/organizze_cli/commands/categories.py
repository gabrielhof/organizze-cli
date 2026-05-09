from __future__ import annotations

import typer

from organizze_cli.commands.helpers import output_from_context
from organizze_cli.console import render
from organizze_cli.models.command_options import CategoryWriteOptions
from organizze_cli.services.categories import CategoryService

app = typer.Typer(help="Manage categories.")


@app.command("list")
def list_categories(ctx: typer.Context) -> None:
    render(CategoryService().list(), output_from_context(ctx))


@app.command("get")
def get_category(ctx: typer.Context, category_id: int) -> None:
    render(CategoryService().get(category_id), output_from_context(ctx))


@app.command("add")
def add_category(
    ctx: typer.Context,
    name: str = typer.Option(..., "--name"),
    color: str = typer.Option("000000", "--color"),
    parent_id: int | None = typer.Option(None, "--parent-id"),
) -> None:
    render(CategoryService().add(CategoryWriteOptions(name=name, color=color, parent_id=parent_id)), output_from_context(ctx))


@app.command("update")
def update_category(
    ctx: typer.Context,
    category_id: int,
    name: str | None = typer.Option(None, "--name"),
    color: str | None = typer.Option(None, "--color"),
    parent_id: int | None = typer.Option(None, "--parent-id"),
) -> None:
    render(CategoryService().update(category_id, CategoryWriteOptions(name=name, color=color, parent_id=parent_id)), output_from_context(ctx))


@app.command("delete")
def delete_category(ctx: typer.Context, category_id: int) -> None:
    render(CategoryService().delete(category_id), output_from_context(ctx))
