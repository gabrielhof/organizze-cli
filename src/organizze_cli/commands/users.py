from __future__ import annotations

import typer

from organizze_cli.commands.helpers import output_from_context
from organizze_cli.console import render
from organizze_cli.services.users import UserService

app = typer.Typer(help="Read Organizze users.")


@app.command("list")
def list_users(ctx: typer.Context) -> None:
    render(UserService().list(), output_from_context(ctx))


@app.command("get")
def get_user(ctx: typer.Context, user_id: int) -> None:
    render(UserService().get(user_id), output_from_context(ctx))
