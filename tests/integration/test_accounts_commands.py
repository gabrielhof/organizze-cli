from __future__ import annotations

import json

from organizze_cli.app import app


def bank_account(**overrides):
    data = {
        "id": 10,
        "name": "Main",
        "institution_id": "manual",
        "institution_name": "Manual",
        "description": None,
        "kind": "checking",
        "archived": False,
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T00:00:00Z",
        "default": True,
        "type": "checking",
    }
    data.update(overrides)
    return data


def test_account_list_sends_auth_user_agent_and_renders_json(runner, httpserver, organizze_env):
    httpserver.expect_request(
        "/accounts",
        method="GET",
        headers={
            "Authorization": organizze_env["authorization"],
            "User-Agent": organizze_env["user_agent"],
        },
    ).respond_with_json([bank_account()])

    result = runner.invoke(app, ["--json", "account", "list"])

    assert result.exit_code == 0, result.output
    payload = json.loads(result.output)
    assert payload[0]["id"] == 10
    assert payload[0]["name"] == "Main"
    httpserver.check_assertions()


def test_account_add_accepts_type_convenience_flag(runner, httpserver, organizze_env):
    httpserver.expect_request(
        "/accounts",
        method="POST",
        json={"name": "Wallet", "type": "checking"},
        headers={
            "Authorization": organizze_env["authorization"],
            "User-Agent": organizze_env["user_agent"],
        },
    ).respond_with_json(bank_account(id=11, name="Wallet", type="checking"), status=201)

    result = runner.invoke(app, ["--json", "account", "add", "--name", "Wallet", "--checking"])

    assert result.exit_code == 0, result.output
    assert json.loads(result.output)["name"] == "Wallet"
    httpserver.check_assertions()
