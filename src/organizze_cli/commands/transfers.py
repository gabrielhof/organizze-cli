from __future__ import annotations

import typer

from organizze_cli.commands.helpers import output_from_context
from organizze_cli.console import render
from organizze_cli.models.command_options import TransferWriteOptions
from organizze_cli.services.transfers import TransferService
from organizze_cli.utils.dates import parse_date

app = typer.Typer(help="Manage transfers.")


@app.command("list")
def list_transfers(ctx: typer.Context) -> None:
    render(TransferService().list(), output_from_context(ctx))


@app.command("get")
def get_transfer(ctx: typer.Context, transfer_id: int) -> None:
    render(TransferService().get(transfer_id), output_from_context(ctx))


@app.command("add")
def add_transfer(ctx: typer.Context, credit_account_id: int = typer.Option(..., "--credit-account-id"), debit_account_id: int = typer.Option(..., "--debit-account-id"), amount_cents: int = typer.Option(..., "--amount-cents"), date: str = typer.Option(..., "--date"), paid: bool | None = typer.Option(None, "--paid/--unpaid"), tag: list[str] | None = typer.Option(None, "--tag")) -> None:
    options = TransferWriteOptions(credit_account_id=credit_account_id, debit_account_id=debit_account_id, amount_cents=amount_cents, date=parse_date(date), paid=paid, tags=tag)
    render(TransferService().add(options), output_from_context(ctx))


@app.command("update")
def update_transfer(ctx: typer.Context, transfer_id: int, description: str | None = typer.Option(None, "--description"), notes: str | None = typer.Option(None, "--notes"), tag: list[str] | None = typer.Option(None, "--tag")) -> None:
    render(TransferService().update(transfer_id, description=description, notes=notes, tags=[{"name": item} for item in tag] if tag else None), output_from_context(ctx))


@app.command("delete")
def delete_transfer(ctx: typer.Context, transfer_id: int) -> None:
    render(TransferService().delete(transfer_id), output_from_context(ctx))
