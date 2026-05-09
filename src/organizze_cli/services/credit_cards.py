from __future__ import annotations

import organizze_api

from organizze_cli.models.command_options import CreditCardWriteOptions
from organizze_cli.sdk import Sdk, handle_api_errors


class CreditCardService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.api = (sdk or Sdk()).credit_cards()

    def list(self):
        return handle_api_errors(self.api.list_credit_cards)

    def get(self, credit_card_id: int):
        return handle_api_errors(lambda: self.api.read_credit_card(credit_card_id))

    def add(self, options: CreditCardWriteOptions):
        return handle_api_errors(lambda: self.api.create_credit_card(_input(options)))

    def update(self, credit_card_id: int, options: CreditCardWriteOptions):
        return handle_api_errors(lambda: self.api.update_credit_card(credit_card_id, _input(options)))

    def delete(self, credit_card_id: int):
        return handle_api_errors(lambda: self.api.delete_credit_card(credit_card_id))

    def list_invoices(self, credit_card_id: int, start_date=None, end_date=None):
        return handle_api_errors(lambda: self.api.list_credit_card_invoices(credit_card_id, start_date, end_date))

    def get_invoice(self, credit_card_id: int, invoice_id: int):
        return handle_api_errors(lambda: self.api.read_credit_card_invoice(credit_card_id, invoice_id))

    def list_invoice_payments(self, credit_card_id: int, invoice_id: int):
        return handle_api_errors(lambda: self.api.list_credit_card_invoice_payments(credit_card_id, invoice_id))


def _input(options: CreditCardWriteOptions) -> organizze_api.CreditCardInput:
    return organizze_api.CreditCardInput(
        name=options.name or "",
        due_day=options.due_day or 1,
        closing_day=options.closing_day or 1,
        card_network=options.card_network,
        limit_cents=options.limit_cents,
        description=options.description,
        default=options.default,
    )
