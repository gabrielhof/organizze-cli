from __future__ import annotations

import json
from typing import Any

import organizze_api
from organizze_api.rest import ApiException

from organizze_cli.config import RuntimeConfig, load_runtime_config
from organizze_cli.exceptions import ApiError
from organizze_cli.utils.serialization import to_jsonable


class Sdk:
    def __init__(self, runtime_config: RuntimeConfig | None = None) -> None:
        self.runtime_config = runtime_config or load_runtime_config()
        configuration = organizze_api.Configuration(
            host=self.runtime_config.api_url,
            username=self.runtime_config.email,
            password=self.runtime_config.token,
        )
        configuration.api_key["userAgent"] = self.runtime_config.user_agent
        self.api_client = organizze_api.ApiClient(configuration)

    def bank_accounts(self) -> organizze_api.BankAccountsApi:
        return organizze_api.BankAccountsApi(self.api_client)

    def budgets(self) -> organizze_api.BudgetsApi:
        return organizze_api.BudgetsApi(self.api_client)

    def categories(self) -> organizze_api.CategoriesApi:
        return organizze_api.CategoriesApi(self.api_client)

    def credit_cards(self) -> organizze_api.CreditCardsApi:
        return organizze_api.CreditCardsApi(self.api_client)

    def transactions(self) -> organizze_api.TransactionsApi:
        return organizze_api.TransactionsApi(self.api_client)

    def users(self) -> organizze_api.UsersApi:
        return organizze_api.UsersApi(self.api_client)

    def raw_request(
        self,
        method: str,
        resource_path: str,
        *,
        path_params: dict[str, Any] | None = None,
        query_params: list[tuple[str, Any]] | None = None,
        body: Any = None,
    ) -> Any:
        params = self.api_client.param_serialize(
            method=method,
            resource_path=resource_path,
            path_params=path_params or {},
            query_params=query_params or [],
            header_params={},
            body=body,
            auth_settings=["basicAuth", "userAgent"],
        )
        response = self.api_client.call_api(*params)
        response.read()
        if not response.data:
            return None
        payload = json.loads(response.data.decode("utf-8"))
        return self.api_client.sanitize_for_serialization(payload)


def handle_api_errors(call):
    try:
        return call()
    except ApiException as exc:
        body = getattr(exc, "body", None)
        message = body or getattr(exc, "reason", None) or str(exc)
        raise ApiError(str(message), status=getattr(exc, "status", None)) from exc


def model_payload(**values: Any) -> dict[str, Any]:
    return to_jsonable({key: value for key, value in values.items() if value is not None})
