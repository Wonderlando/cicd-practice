"""Tests for the database layer. Replace each pytest.skip(...) with a real test."""

import pytest

from agent.db import run_query


def test_counts_all_customers():
    # A finished example: run something, then assert what should be true.
    rows = run_query("SELECT COUNT(*) FROM customers")
    assert rows == [(5,)]


def test_revenue_excludes_refunds():
    # TODO: total the revenue column in the valid_orders view.
    # Work out the right answer by hand from the table in data/seed.py.
    revenue = run_query("SELECT SUM(revenue) FROM valid_orders")[0][0]
    assert revenue == pytest.approx(100 + 50 + 25 + 40)


def test_active_customers():
    # TODO: select the names in the active_customers view, ordered by name.
    # Who should be there? Who should not, and why?
    active_customers = run_query("SELECT name FROM active_customers ORDER BY name")
    assert active_customers == [("Ada",), ("Dev",)]


def test_rejects_delete():
    # TODO: check that a DELETE raises sqlite3.OperationalError.
    # Hint: import sqlite3, then look up "pytest.raises".
    import sqlite3
    with pytest.raises(sqlite3.OperationalError):
        run_query("DELETE FROM customers WHERE id = 1")


def test_row_limit():
    # TODO: ask for all orders with max_rows=2. How many rows should come back?
    rows = run_query("SELECT * FROM orders", max_rows=2)
    assert len(rows) == 2


def test_bad_sql_raises_error():
    # TODO: query a table that doesn't exist and check that it raises an error.
    # Extra: use the match= argument to check the message too.
    import sqlite3
    with pytest.raises(sqlite3.OperationalError):
        run_query("SELECT * FROM foo")
