from __future__ import annotations

import typer

from organizze_cli.commands.helpers import choose_enum, output_from_context
from organizze_cli.console import render
from organizze_cli.models.command_options import AccountWriteOptions
from organizze_cli.services.accounts import AccountService

app = typer.Typer(help="Manage bank accounts.")


@app.command("list")
def list_accounts(ctx: typer.Context) -> None:
    render(AccountService().list(), output_from_context(ctx))


@app.command("get")
def get_account(ctx: typer.Context, account_id: int) -> None:
    render(AccountService().get(account_id), output_from_context(ctx))


@app.command("add")
def add_account(
    ctx: typer.Context,
    name: str = typer.Option(..., "--name"),
    type_: str | None = typer.Option(None, "--type"),
    checking: bool = typer.Option(False, "--checking"),
    savings: bool = typer.Option(False, "--savings"),
    other: bool = typer.Option(False, "--other"),
    description: str | None = typer.Option(None, "--description"),
    default: bool | None = typer.Option(None, "--default/--no-default"),
) -> None:
    selected_type = choose_enum(type_, {"checking": checking, "savings": savings, "other": other}, "account type")
    options = AccountWriteOptions(name=name, type=selected_type, description=description, default=default)
    render(AccountService().add(options), output_from_context(ctx))


@app.command("update")
def update_account(
    ctx: typer.Context,
    account_id: int,
    name: str | None = typer.Option(None, "--name"),
    type_: str | None = typer.Option(None, "--type"),
    checking: bool = typer.Option(False, "--checking"),
    savings: bool = typer.Option(False, "--savings"),
    other: bool = typer.Option(False, "--other"),
    description: str | None = typer.Option(None, "--description"),
    default: bool | None = typer.Option(None, "--default/--no-default"),
) -> None:
    selected_type = choose_enum(type_, {"checking": checking, "savings": savings, "other": other}, "account type")
    options = AccountWriteOptions(name=name, type=selected_type, description=description, default=default)
    render(AccountService().update(account_id, options), output_from_context(ctx))


@app.command("delete")
def delete_account(ctx: typer.Context, account_id: int) -> None:
    render(AccountService().delete(account_id), output_from_context(ctx))
