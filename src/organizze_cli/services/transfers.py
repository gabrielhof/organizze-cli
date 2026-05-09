from __future__ import annotations

from organizze_cli.models.command_options import TransferWriteOptions
from organizze_cli.sdk import Sdk, handle_api_errors, model_payload


class TransferService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.sdk = sdk or Sdk()

    def list(self):
        return handle_api_errors(lambda: self.sdk.raw_request("GET", "/transfers"))

    def get(self, transfer_id: int):
        return handle_api_errors(lambda: self.sdk.raw_request("GET", "/transfers/{transferID}", path_params={"transferID": transfer_id}))

    def add(self, options: TransferWriteOptions):
        body = model_payload(
            credit_account_id=options.credit_account_id,
            debit_account_id=options.debit_account_id,
            amount_cents=options.amount_cents,
            date=options.date,
            paid=options.paid,
            tags=[{"name": tag} for tag in options.tags] if options.tags else None,
        )
        return handle_api_errors(lambda: self.sdk.raw_request("POST", "/transfers", body=body))

    def update(self, transfer_id: int, **values):
        return handle_api_errors(lambda: self.sdk.raw_request("PUT", "/transfers/{transferID}", path_params={"transferID": transfer_id}, body=model_payload(**values)))

    def delete(self, transfer_id: int):
        return handle_api_errors(lambda: self.sdk.raw_request("DELETE", "/transfers/{transferID}", path_params={"transferID": transfer_id}))
