from __future__ import annotations

import pytest


@pytest.fixture
def organizze_env(monkeypatch, tmp_path, httpserver):
    monkeypatch.setenv("ORGANIZZE_CONFIG", str(tmp_path / "config.toml"))
    monkeypatch.setenv("ORGANIZZE_EMAIL", "person@example.com")
    monkeypatch.setenv("ORGANIZZE_TOKEN", "secret-token")
    monkeypatch.setenv("ORGANIZZE_API_URL", httpserver.url_for("").rstrip("/"))
    monkeypatch.delenv("ORGANIZZE_USER_AGENT", raising=False)
    return {
        "authorization": "Basic cGVyc29uQGV4YW1wbGUuY29tOnNlY3JldC10b2tlbg==",
        "user_agent": "organizze-cli (person@example.com)",
    }
