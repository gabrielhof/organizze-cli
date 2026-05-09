from __future__ import annotations

from organizze_cli.sdk import Sdk, handle_api_errors


class BudgetService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.api = (sdk or Sdk()).budgets()

    def list(self, year: int | None = None, month: int | None = None):
        if year and month:
            return handle_api_errors(lambda: self.api.list_monthly_budgets(year, month))
        if year:
            return handle_api_errors(lambda: self.api.list_annual_budgets(year))
        return handle_api_errors(self.api.list_current_month_budgets)
