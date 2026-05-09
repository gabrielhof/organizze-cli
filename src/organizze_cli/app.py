from __future__ import annotations

import typer

from organizze_cli import __version__
from organizze_cli.commands import accounts, budgets, categories, config, credit_cards, transactions, transfers, users
from organizze_cli.commands.helpers import choose_enum
from organizze_cli.exceptions import OrganizzeCliError

app = typer.Typer(no_args_is_help=False, invoke_without_command=True, help="CLI for the Organizze personal finance API.")
app.add_typer(config.app, name="config")
app.add_typer(accounts.app, name="account")
app.add_typer(categories.app, name="category")
app.add_typer(credit_cards.app, name="credit-card")
app.add_typer(transactions.app, name="transaction")
app.add_typer(transfers.app, name="transfer")
app.add_typer(budgets.app, name="budget")
app.add_typer(users.app, name="user")


@app.callback()
def callback(
    ctx: typer.Context,
    version: bool = typer.Option(False, "--version", help="Show the version and exit."),
    output: str | None = typer.Option(None, "--output", help="Output format: table or json."),
    json_output: bool = typer.Option(False, "--json", help="Shortcut for --output json."),
    table_output: bool = typer.Option(False, "--table", help="Shortcut for --output table."),
) -> None:
    if version:
        typer.echo(__version__)
        raise typer.Exit()

    selected_output = choose_enum(output, {"json": json_output, "table": table_output}, "output")

    if selected_output not in (None, "json", "table"):
        raise typer.BadParameter("Output must be 'json' or 'table'.")

    ctx.obj = {"output": selected_output or "table"}
    if ctx.invoked_subcommand is None:
        typer.echo(ctx.get_help())
        raise typer.Exit()


def main() -> None:
    try:
        app()
    except typer.Exit as exc:
        raise exc
    except OrganizzeCliError as exc:
        typer.secho(str(exc), fg=typer.colors.RED, err=True)
        raise typer.Exit(1) from exc
