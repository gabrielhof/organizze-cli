from __future__ import annotations

import organizze_api

from organizze_cli.models.command_options import TransactionUpdateOptions, TransactionWriteOptions
from organizze_cli.sdk import Sdk, handle_api_errors, model_payload


class TransactionService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.api = (sdk or Sdk()).transactions()

    def list(self, start_date=None, end_date=None, account_id: int | None = None):
        return handle_api_errors(lambda: self.api.list_transactions(start_date, end_date, account_id))

    def get(self, transaction_id: int):
        return handle_api_errors(lambda: self.api.read_transaction(transaction_id))

    def add(self, options: TransactionWriteOptions, *, kind: str = "normal"):
        request = organizze_api.CreateTransactionRequest(actual_instance=_create_payload(options, kind))
        return handle_api_errors(lambda: self.api.create_transaction(request))

    def update(self, transaction_id: int, options: TransactionUpdateOptions):
        request = organizze_api.UpdateTransactionRequest(**_update_payload(options))
        return handle_api_errors(lambda: self.api.update_transaction(transaction_id, request))

    def delete(self, transaction_id: int, *, update_future: bool | None = None, update_all: bool | None = None):
        request = organizze_api.DeleteTransactionRequest(update_future=update_future, update_all=update_all)
        return handle_api_errors(lambda: self.api.delete_transaction(transaction_id, request))


def _tags(names: list[str] | None):
    if not names:
        return None
    return [organizze_api.Tag(name=name) for name in names]


def _base_payload(options: TransactionWriteOptions) -> dict:
    return model_payload(
        description=options.description,
        date=options.date,
        paid=options.paid,
        amount_cents=options.amount_cents,
        account_id=options.account_id,
        category_id=options.category_id,
        notes=options.notes,
        credit_card_id=options.credit_card_id,
        credit_card_invoice_id=options.credit_card_invoice_id,
        tags=_tags(options.tags),
    )


def _create_payload(options: TransactionWriteOptions, kind: str):
    payload = _base_payload(options)
    if kind == "normal":
        return organizze_api.TransactionInput(**payload)
    if kind == "recurring":
        payload["recurrence_attributes"] = {"periodicity": options.periodicity}
        return payload
    if kind == "installment":
        payload["installments_attributes"] = {"periodicity": options.periodicity, "total": options.total}
        return payload
    raise ValueError(f"Unsupported transaction kind: {kind}")


def _update_payload(options: TransactionUpdateOptions) -> dict:
    return model_payload(
        description=options.description,
        date=options.date,
        paid=options.paid,
        amount_cents=options.amount_cents,
        account_id=options.account_id,
        category_id=options.category_id,
        notes=options.notes,
        credit_card_id=options.credit_card_id,
        tags=_tags(options.tags),
        update_future=options.update_future,
        update_all=options.update_all,
    )
