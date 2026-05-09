from __future__ import annotations

import typer

from organizze_cli.commands.helpers import output_from_context
from organizze_cli.console import render
from organizze_cli.models.command_options import CreditCardWriteOptions
from organizze_cli.services.credit_cards import CreditCardService
from organizze_cli.utils.dates import parse_date

app = typer.Typer(help="Manage credit cards.")
invoice_app = typer.Typer(help="Manage credit card invoices.")
payment_app = typer.Typer(help="Manage credit card invoice payments.")
app.add_typer(invoice_app, name="invoice")
invoice_app.add_typer(payment_app, name="payment")


@app.command("list")
def list_credit_cards(ctx: typer.Context) -> None:
    render(CreditCardService().list(), output_from_context(ctx))


@app.command("get")
def get_credit_card(ctx: typer.Context, credit_card_id: int) -> None:
    render(CreditCardService().get(credit_card_id), output_from_context(ctx))


@app.command("add")
def add_credit_card(
    ctx: typer.Context,
    name: str = typer.Option(..., "--name"),
    due_day: int = typer.Option(..., "--due-day"),
    closing_day: int = typer.Option(..., "--closing-day"),
    card_network: str | None = typer.Option(None, "--card-network"),
    limit_cents: int | None = typer.Option(None, "--limit-cents"),
    description: str | None = typer.Option(None, "--description"),
) -> None:
    options = CreditCardWriteOptions(name=name, due_day=due_day, closing_day=closing_day, card_network=card_network, limit_cents=limit_cents, description=description)
    render(CreditCardService().add(options), output_from_context(ctx))


@app.command("update")
def update_credit_card(
    ctx: typer.Context,
    credit_card_id: int,
    name: str | None = typer.Option(None, "--name"),
    due_day: int | None = typer.Option(None, "--due-day"),
    closing_day: int | None = typer.Option(None, "--closing-day"),
    card_network: str | None = typer.Option(None, "--card-network"),
    limit_cents: int | None = typer.Option(None, "--limit-cents"),
    description: str | None = typer.Option(None, "--description"),
) -> None:
    options = CreditCardWriteOptions(name=name, due_day=due_day, closing_day=closing_day, card_network=card_network, limit_cents=limit_cents, description=description)
    render(CreditCardService().update(credit_card_id, options), output_from_context(ctx))


@app.command("delete")
def delete_credit_card(ctx: typer.Context, credit_card_id: int) -> None:
    render(CreditCardService().delete(credit_card_id), output_from_context(ctx))


@invoice_app.command("list")
def list_invoices(ctx: typer.Context, credit_card_id: int, start_date: str | None = typer.Option(None, "--start-date"), end_date: str | None = typer.Option(None, "--end-date")) -> None:
    render(CreditCardService().list_invoices(credit_card_id, parse_date(start_date), parse_date(end_date)), output_from_context(ctx))


@invoice_app.command("get")
def get_invoice(ctx: typer.Context, credit_card_id: int, invoice_id: int) -> None:
    render(CreditCardService().get_invoice(credit_card_id, invoice_id), output_from_context(ctx))


@payment_app.command("list")
def list_invoice_payments(ctx: typer.Context, credit_card_id: int, invoice_id: int) -> None:
    render(CreditCardService().list_invoice_payments(credit_card_id, invoice_id), output_from_context(ctx))
