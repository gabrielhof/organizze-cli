from __future__ import annotations

from typer.testing import CliRunner


def pytest_configure(config):
    config.addinivalue_line("markers", "integration: command integration tests")


import pytest


@pytest.fixture
def runner() -> CliRunner:
    return CliRunner()
