from __future__ import annotations

from organizze_cli.models.command_options import AccountWriteOptions
from organizze_cli.sdk import Sdk, handle_api_errors, model_payload


class AccountService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.sdk = sdk or Sdk()
        self.api = self.sdk.bank_accounts()

    def list(self):
        return handle_api_errors(self.api.list_bank_accounts)

    def get(self, account_id: int):
        return handle_api_errors(lambda: self.api.read_bank_account(account_id))

    def add(self, options: AccountWriteOptions):
        return handle_api_errors(lambda: self.sdk.raw_request("POST", "/accounts", body=_payload(options)))

    def update(self, account_id: int, options: AccountWriteOptions):
        return handle_api_errors(lambda: self.sdk.raw_request("PUT", "/accounts/{bankAccountID}", path_params={"bankAccountID": account_id}, body=_payload(options)))

    def delete(self, account_id: int):
        return handle_api_errors(lambda: self.api.delete_bank_account(account_id))


def _payload(options: AccountWriteOptions) -> dict:
    return model_payload(
        name=options.name,
        type=options.type,
        description=options.description,
        default=options.default,
    )
