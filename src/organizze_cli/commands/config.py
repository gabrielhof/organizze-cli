from __future__ import annotations

from typing import Annotated

import typer

from organizze_cli.config import ConfigStore, display_config_key, mask_secret, normalize_config_key, resolve_user_agent
from organizze_cli.console import render

app = typer.Typer(help="Manage local Organizze CLI configuration.")


@app.command("set")
def set_value(key: str, value: Annotated[str | None, typer.Argument()] = None) -> None:
    normalized = normalize_config_key(key)
    if value is None:
        if normalized != "token":
            raise typer.BadParameter(f"Value is required for {display_config_key(normalized)}.")
        value = typer.prompt("Organizze API token", hide_input=True)
    ConfigStore().set(normalized, value)
    typer.echo(f"{display_config_key(normalized)} set")


@app.command("get")
def get_value(key: str, reveal: bool = typer.Option(False, "--reveal")) -> None:
    normalized = normalize_config_key(key)
    values = ConfigStore().read()
    value = values.get(normalized)
    if normalized == "token" and not reveal:
        value = mask_secret(value)
    if value is not None:
        typer.echo(value)


@app.command("list")
def list_values(reveal_token: bool = typer.Option(False, "--reveal-token")) -> None:
    values = ConfigStore().read()
    displayed = {}
    for key, value in values.items():
        shown = mask_secret(value) if key == "token" and not reveal_token else value
        displayed[display_config_key(key)] = shown
    if "email" in values:
        displayed.setdefault("resolved-user-agent", resolve_user_agent(values["email"], values.get("user_agent")))
    render(displayed)


@app.command("unset")
def unset_value(key: str) -> None:
    normalized = normalize_config_key(key)
    ConfigStore().unset(normalized)
    typer.echo(f"{display_config_key(normalized)} unset")
