"""All database access goes through this file."""

import os
import sqlite3
from contextlib import closing
from pathlib import Path


def connect() -> sqlite3.Connection:
    """Open the database in read-only mode."""
    path = Path(os.environ.get("DB_PATH", "data/sample.db")).resolve()
    return sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)


def run_query(sql: str, max_rows: int = 100) -> list[tuple]:
    """Run a query and return at most max_rows rows."""
    with closing(connect()) as conn:
        return conn.execute(sql).fetchmany(max_rows)
