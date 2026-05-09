from __future__ import annotations


class OrganizzeCliError(Exception):
    """Base exception for user-facing CLI errors."""


class ConfigError(OrganizzeCliError):
    """Raised when required configuration is missing or invalid."""


class ApiError(OrganizzeCliError):
    def __init__(self, message: str, status: int | None = None) -> None:
        self.status = status
        super().__init__(message)
