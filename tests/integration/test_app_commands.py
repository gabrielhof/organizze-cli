from __future__ import annotations

from organizze_cli.app import app


def test_no_args_shows_help_without_traceback(runner):
    result = runner.invoke(app, [])

    assert result.exit_code == 0
    assert "Usage: " in result.output
    assert "Traceback" not in result.output
    assert "NoArgsIsHelpError" not in result.output


def test_invalid_output_shows_usage_without_traceback(runner):
    result = runner.invoke(app, ["--output", "xml", "account", "list"])

    assert result.exit_code != 0
    assert "Output must be 'json' or 'table'." in result.output
    assert "Traceback" not in result.output
