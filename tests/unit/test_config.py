from __future__ import annotations

from organizze_cli.config import ConfigStore, mask_secret, resolve_user_agent


def test_resolve_user_agent_defaults_and_appends_email():
    assert resolve_user_agent("person@example.com") == "organizze-cli (person@example.com)"
    assert resolve_user_agent("person@example.com", "custom") == "custom (person@example.com)"
    assert resolve_user_agent("person@example.com", "custom other@example.com") == "custom other@example.com"


def test_config_store_round_trips_values(tmp_path):
    store = ConfigStore(tmp_path / "config.toml")
    store.set("email", "person@example.com")
    store.set("token", "secret-token")

    assert store.read()["email"] == "person@example.com"
    assert store.read()["token"] == "secret-token"
    assert mask_secret("secret-token") == "secr****oken"
