from __future__ import annotations

import typer

from organizze_cli.commands.helpers import PERIODICITIES, choose_enum, output_from_context
from organizze_cli.console import render
from organizze_cli.models.command_options import TransactionUpdateOptions, TransactionWriteOptions
from organizze_cli.services.transactions import TransactionService
from organizze_cli.utils.dates import parse_date

app = typer.Typer(help="Manage transactions.")
recurring_app = typer.Typer(help="Manage recurring transactions.")
installment_app = typer.Typer(help="Manage installment transactions.")
app.add_typer(recurring_app, name="recurring")
app.add_typer(installment_app, name="installment")


@app.command("list")
def list_transactions(ctx: typer.Context, start_date: str | None = typer.Option(None, "--start-date"), end_date: str | None = typer.Option(None, "--end-date"), account_id: int | None = typer.Option(None, "--account-id")) -> None:
    render(TransactionService().list(parse_date(start_date), parse_date(end_date), account_id), output_from_context(ctx))


@app.command("get")
def get_transaction(ctx: typer.Context, transaction_id: int) -> None:
    render(TransactionService().get(transaction_id), output_from_context(ctx))


@app.command("add")
def add_transaction(
    ctx: typer.Context,
    description: str = typer.Option(..., "--description"),
    date: str = typer.Option(..., "--date"),
    amount_cents: int = typer.Option(..., "--amount-cents"),
    category_id: int = typer.Option(..., "--category-id"),
    account_id: int | None = typer.Option(None, "--account-id"),
    paid: bool | None = typer.Option(None, "--paid/--unpaid"),
    notes: str | None = typer.Option(None, "--notes"),
    tag: list[str] | None = typer.Option(None, "--tag"),
) -> None:
    options = TransactionWriteOptions(description=description, date=parse_date(date), amount_cents=amount_cents, category_id=category_id, account_id=account_id, paid=paid, notes=notes, tags=tag)
    render(TransactionService().add(options), output_from_context(ctx))


@recurring_app.command("add")
def add_recurring_transaction(ctx: typer.Context, description: str = typer.Option(..., "--description"), date: str = typer.Option(..., "--date"), amount_cents: int = typer.Option(..., "--amount-cents"), category_id: int = typer.Option(..., "--category-id"), periodicity: str | None = typer.Option(None, "--periodicity"), monthly: bool = typer.Option(False, "--monthly"), yearly: bool = typer.Option(False, "--yearly"), weekly: bool = typer.Option(False, "--weekly"), biweekly: bool = typer.Option(False, "--biweekly"), bimonthly: bool = typer.Option(False, "--bimonthly"), trimonthly: bool = typer.Option(False, "--trimonthly"), account_id: int | None = typer.Option(None, "--account-id"), paid: bool | None = typer.Option(None, "--paid/--unpaid"), notes: str | None = typer.Option(None, "--notes"), tag: list[str] | None = typer.Option(None, "--tag")) -> None:
    selected = choose_enum(periodicity, {"monthly": monthly, "yearly": yearly, "weekly": weekly, "biweekly": biweekly, "bimonthly": bimonthly, "trimonthly": trimonthly}, "periodicity")
    if selected is None:
        raise typer.BadParameter("Periodicity is required.")
    options = TransactionWriteOptions(description=description, date=parse_date(date), amount_cents=amount_cents, category_id=category_id, account_id=account_id, paid=paid, notes=notes, tags=tag, periodicity=selected)
    render(TransactionService().add(options, kind="recurring"), output_from_context(ctx))


@installment_app.command("add")
def add_installment_transaction(ctx: typer.Context, description: str = typer.Option(..., "--description"), date: str = typer.Option(..., "--date"), amount_cents: int = typer.Option(..., "--amount-cents"), category_id: int = typer.Option(..., "--category-id"), total: int = typer.Option(..., "--total"), periodicity: str | None = typer.Option(None, "--periodicity"), monthly: bool = typer.Option(False, "--monthly"), yearly: bool = typer.Option(False, "--yearly"), weekly: bool = typer.Option(False, "--weekly"), biweekly: bool = typer.Option(False, "--biweekly"), bimonthly: bool = typer.Option(False, "--bimonthly"), trimonthly: bool = typer.Option(False, "--trimonthly"), account_id: int | None = typer.Option(None, "--account-id"), paid: bool | None = typer.Option(None, "--paid/--unpaid"), notes: str | None = typer.Option(None, "--notes"), tag: list[str] | None = typer.Option(None, "--tag")) -> None:
    selected = choose_enum(periodicity, {"monthly": monthly, "yearly": yearly, "weekly": weekly, "biweekly": biweekly, "bimonthly": bimonthly, "trimonthly": trimonthly}, "periodicity")
    if selected is None:
        raise typer.BadParameter("Periodicity is required.")
    options = TransactionWriteOptions(description=description, date=parse_date(date), amount_cents=amount_cents, category_id=category_id, account_id=account_id, paid=paid, notes=notes, tags=tag, periodicity=selected, total=total)
    render(TransactionService().add(options, kind="installment"), output_from_context(ctx))


@app.command("update")
def update_transaction(ctx: typer.Context, transaction_id: int, description: str | None = typer.Option(None, "--description"), date: str | None = typer.Option(None, "--date"), amount_cents: int | None = typer.Option(None, "--amount-cents"), category_id: int | None = typer.Option(None, "--category-id"), account_id: int | None = typer.Option(None, "--account-id"), paid: bool | None = typer.Option(None, "--paid/--unpaid"), notes: str | None = typer.Option(None, "--notes"), tag: list[str] | None = typer.Option(None, "--tag"), update_future: bool | None = typer.Option(None, "--update-future"), update_all: bool | None = typer.Option(None, "--update-all")) -> None:
    options = TransactionUpdateOptions(description=description, date=parse_date(date), amount_cents=amount_cents, category_id=category_id, account_id=account_id, paid=paid, notes=notes, tags=tag, update_future=update_future, update_all=update_all)
    render(TransactionService().update(transaction_id, options), output_from_context(ctx))


@app.command("delete")
def delete_transaction(ctx: typer.Context, transaction_id: int, update_future: bool | None = typer.Option(None, "--update-future"), update_all: bool | None = typer.Option(None, "--update-all")) -> None:
    render(TransactionService().delete(transaction_id, update_future=update_future, update_all=update_all), output_from_context(ctx))
