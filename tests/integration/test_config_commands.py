from __future__ import annotations

from organizze_cli.app import app


def test_config_set_get_list_unset_uses_git_style_keys(runner, monkeypatch, tmp_path):
    monkeypatch.setenv("ORGANIZZE_CONFIG", str(tmp_path / "config.toml"))

    assert runner.invoke(app, ["config", "set", "email", "person@example.com"]).exit_code == 0
    assert runner.invoke(app, ["config", "set", "token", "secret-token"]).exit_code == 0

    result = runner.invoke(app, ["config", "get", "email"])
    assert result.exit_code == 0
    assert "person@example.com" in result.output

    result = runner.invoke(app, ["config", "list"])
    assert result.exit_code == 0
    assert "resolved-user-agent" in result.output
    assert "organizze-cli (person@example.com)" in result.output

    assert runner.invoke(app, ["config", "unset", "token"]).exit_code == 0
    assert "token" not in (tmp_path / "config.toml").read_text()


def test_config_set_token_can_prompt_without_argument(runner, monkeypatch, tmp_path):
    monkeypatch.setenv("ORGANIZZE_CONFIG", str(tmp_path / "config.toml"))

    result = runner.invoke(app, ["config", "set", "token"], input="prompt-token\nprompt-token\n")

    assert result.exit_code == 0
    assert "token set" in result.output
    assert "prompt-token" not in result.output
    assert 'token = "prompt-token"' in (tmp_path / "config.toml").read_text()


def test_config_set_non_token_requires_value(runner, monkeypatch, tmp_path):
    monkeypatch.setenv("ORGANIZZE_CONFIG", str(tmp_path / "config.toml"))

    result = runner.invoke(app, ["config", "set", "email"])

    assert result.exit_code != 0
    assert "Value is required for email." in result.output
