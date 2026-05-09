from __future__ import annotations

from organizze_cli.app import app


def transaction(**overrides):
    data = {
        "id": 100,
        "description": "Lunch",
        "date": "2026-01-02",
        "paid": True,
        "amount_cents": -2500,
        "total_installments": 1,
        "installment": 1,
        "recurring": False,
        "account_id": 10,
        "category_id": 20,
        "notes": None,
        "attachments_count": 0,
        "credit_card_id": None,
        "credit_card_invoice_id": None,
        "paid_credit_card_id": None,
        "paid_credit_card_invoice_id": None,
        "oposite_transaction_id": None,
        "oposite_account_id": None,
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T00:00:00Z",
        "tags": [],
        "attachments": [],
    }
    data.update(overrides)
    return data


def test_transaction_add_sends_expected_body(runner, httpserver, organizze_env):
    httpserver.expect_request(
        "/transactions",
        method="POST",
        json={
            "description": "Lunch",
            "date": "2026-01-02",
            "paid": True,
            "amount_cents": -2500,
            "account_id": 10,
            "category_id": 20,
            "tags": [{"name": "food"}],
        },
    ).respond_with_json(transaction(), status=201)

    result = runner.invoke(
        app,
        [
            "--json",
            "transaction",
            "add",
            "--description",
            "Lunch",
            "--date",
            "2026-01-02",
            "--amount-cents",
            "-2500",
            "--account-id",
            "10",
            "--category-id",
            "20",
            "--paid",
            "--tag",
            "food",
        ],
    )

    assert result.exit_code == 0, result.output
    httpserver.check_assertions()


def test_conflicting_periodicity_shortcuts_fail(runner, organizze_env):
    result = runner.invoke(
        app,
        [
            "transaction",
            "recurring",
            "add",
            "--description",
            "Rent",
            "--date",
            "2026-01-01",
            "--amount-cents",
            "-1000",
            "--category-id",
            "20",
            "--monthly",
            "--yearly",
        ],
    )

    assert result.exit_code != 0
    assert "Use only one periodicity convenience flag" in result.output
