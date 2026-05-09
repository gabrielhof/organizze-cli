from __future__ import annotations

from organizze_cli.sdk import Sdk, handle_api_errors


class UserService:
    def __init__(self, sdk: Sdk | None = None) -> None:
        self.api = (sdk or Sdk()).users()

    def list(self):
        return handle_api_errors(self.api.list_users)

    def get(self, user_id: int):
        return handle_api_errors(lambda: self.api.read_user(user_id))
