"""Shared test setup. pytest loads this file automatically."""

import pytest

from data.seed import build


@pytest.fixture(autouse=True)
def sample_db(tmp_path, monkeypatch):
    """Give every test its own fresh database, so tests can't affect each other."""
    path = tmp_path / "test.db"
    build(path)
    monkeypatch.setenv("DB_PATH", str(path))
