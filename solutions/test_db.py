"""Step 1 solution. Compare with your tests/test_db.py."""

import sqlite3

import pytest

from agent.db import run_query


def test_counts_all_customers():
    rows = run_query("SELECT COUNT(*) FROM customers")
    assert rows == [(5,)]


def test_revenue_excludes_refunds():
    # 100 + 50 + 25 + 40. Cleo's refunded 75 is left out.
    assert run_query("SELECT SUM(revenue) FROM valid_orders") == [(215.0,)]


def test_active_customers():
    # Ben's order is too old, Cleo's was refunded, and Eve has none.
    rows = run_query("SELECT name FROM active_customers ORDER BY name")
    assert rows == [("Ada",), ("Dev",)]


def test_rejects_delete():
    with pytest.raises(sqlite3.OperationalError, match="readonly"):
        run_query("DELETE FROM orders")


def test_row_limit():
    assert len(run_query("SELECT * FROM orders", max_rows=2)) == 2


def test_bad_sql_raises_error():
    with pytest.raises(sqlite3.OperationalError, match="no such table"):
        run_query("SELECT * FROM not_a_table")
