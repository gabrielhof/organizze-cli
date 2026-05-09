from __future__ import annotations

import organizze_api

from organizze_cli.models.command_options import CategoryWriteOptions
from organizze_cli.sdk import Sdk, handle_api_errors


class CategoryService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.api = (sdk or Sdk()).categories()

    def list(self):
        return handle_api_errors(self.api.list_categories)

    def get(self, category_id: int):
        return handle_api_errors(lambda: self.api.read_category(category_id))

    def add(self, options: CategoryWriteOptions):
        return handle_api_errors(lambda: self.api.create_category(_input(options)))

    def update(self, category_id: int, options: CategoryWriteOptions):
        return handle_api_errors(lambda: self.api.update_category(category_id, _input(options)))

    def delete(self, category_id: int):
        return handle_api_errors(lambda: self.api.delete_category(category_id))


def _input(options: CategoryWriteOptions) -> organizze_api.CategoryInput:
    return organizze_api.CategoryInput(
        name=options.name or "",
        color=(options.color or "000000").removeprefix("#"),
        parent_id=options.parent_id,
    )
