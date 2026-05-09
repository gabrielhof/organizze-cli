from __future__ import annotations

import os
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from organizze_cli.exceptions import ConfigError

DEFAULT_API_URL = "https://api.organizze.com.br/rest/v2"
CONFIG_ENV = "ORGANIZZE_CONFIG"
ENV_KEYS = {
    "email": "ORGANIZZE_EMAIL",
    "token": "ORGANIZZE_TOKEN",
    "user_agent": "ORGANIZZE_USER_AGENT",
    "api_url": "ORGANIZZE_API_URL",
}
VALID_CONFIG_KEYS = {"email", "token", "user-agent", "api-url"}
EMAIL_RE = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")


@dataclass(frozen=True)
class RuntimeConfig:
    email: str
    token: str
    user_agent: str
    api_url: str = DEFAULT_API_URL


class ConfigStore:
    def __init__(self, path: Path | None = None) -> None:
        self.path = path or default_config_path()

    def read(self) -> dict[str, Any]:
        if not self.path.exists():
            return {}
        with self.path.open("rb") as file:
            return dict(tomllib.load(file))

    def write(self, values: dict[str, Any]) -> None:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            lines = [f'{key} = "{_escape_toml(str(value))}"' for key, value in sorted(values.items())]
            self.path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
        except OSError as exc:
            raise ConfigError(f"Unable to write config file at {self.path}: {exc}") from exc

    def set(self, key: str, value: str) -> None:
        normalized = normalize_config_key(key)
        values = self.read()
        values[normalized] = value
        self.write(values)

    def unset(self, key: str) -> bool:
        normalized = normalize_config_key(key)
        values = self.read()
        existed = normalized in values
        values.pop(normalized, None)
        self.write(values)
        return existed


def default_config_path() -> Path:
    override = os.environ.get(CONFIG_ENV)
    if override:
        return Path(override).expanduser()
    return Path.home() / ".organizze" / "config.toml"


def normalize_config_key(key: str) -> str:
    normalized = key.replace("_", "-")
    if normalized not in VALID_CONFIG_KEYS:
        valid = ", ".join(sorted(VALID_CONFIG_KEYS))
        raise ConfigError(f"Unknown config key '{key}'. Valid keys: {valid}.")
    return normalized.replace("-", "_")


def display_config_key(key: str) -> str:
    return key.replace("_", "-")


def load_runtime_config(store: ConfigStore | None = None) -> RuntimeConfig:
    store = store or ConfigStore()
    values = store.read()
    email = os.environ.get(ENV_KEYS["email"]) or values.get("email")
    token = os.environ.get(ENV_KEYS["token"]) or values.get("token")
    api_url = os.environ.get(ENV_KEYS["api_url"]) or values.get("api_url") or DEFAULT_API_URL
    user_agent = os.environ.get(ENV_KEYS["user_agent"]) or values.get("user_agent")

    missing = [name for name, value in {"email": email, "token": token}.items() if not value]
    if missing:
        raise ConfigError(
            "Missing Organizze config: "
            + ", ".join(missing)
            + ". Run 'organizze config set email EMAIL' and 'organizze config set token TOKEN'."
        )
    resolved_user_agent = resolve_user_agent(str(email), str(user_agent) if user_agent else None)
    return RuntimeConfig(
        email=str(email),
        token=str(token),
        user_agent=resolved_user_agent,
        api_url=str(api_url).rstrip("/"),
    )


def resolve_user_agent(email: str, custom_user_agent: str | None = None) -> str:
    if not custom_user_agent:
        return f"organizze-cli ({email})"
    if EMAIL_RE.search(custom_user_agent):
        return custom_user_agent
    return f"{custom_user_agent} ({email})"


def mask_secret(value: str | None) -> str:
    if not value:
        return ""
    if len(value) <= 8:
        return "*" * len(value)
    return f"{value[:4]}{'*' * (len(value) - 8)}{value[-4:]}"


def _escape_toml(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')
