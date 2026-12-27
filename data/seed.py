"""Build the sample database. Run with: python data/seed.py

Customer  Orders
Ada       $100, 5 days ago
Ben       $50, 200 days ago
Cleo      $75, 10 days ago, refunded
Dev       $25, 30 days ago, and $40, 120 days ago
Eve       none

Business rules:
- Revenue excludes refunded orders and is in dollars.
- An active customer has a non-refunded order in the last 90 days.
"""

import os
import sqlite3
from contextlib import closing
from datetime import UTC, datetime, timedelta
from pathlib import Path

CUSTOMERS = [(1, "Ada"), (2, "Ben"), (3, "Cleo"), (4, "Dev"), (5, "Eve")]

# (id, customer_id, days_ago, total_cents, status)
ORDERS = [
    (1, 1, 5, 10000, "complete"),
    (2, 2, 200, 5000, "complete"),
    (3, 3, 10, 7500, "refunded"),
    (4, 4, 30, 2500, "complete"),
    (5, 4, 120, 4000, "complete"),
]

SCHEMA = """
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    order_date TEXT NOT NULL,
    total_cents INTEGER NOT NULL,
    status TEXT NOT NULL
);

CREATE VIEW valid_orders AS
SELECT id, customer_id, order_date, total_cents / 100.0 AS revenue
FROM orders
WHERE status != 'refunded';

CREATE VIEW active_customers AS
SELECT *
FROM customers
WHERE id IN (
    SELECT customer_id FROM valid_orders
    WHERE order_date >= date('now', '-90 days')
);
"""


def build(path: str | Path) -> None:
    """Create a fresh database at path, replacing any existing one."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.unlink(missing_ok=True)
    today = datetime.now(UTC).date()
    orders = [
        (id_, customer, (today - timedelta(days=days)).isoformat(), cents, status)
        for id_, customer, days, cents, status in ORDERS
    ]
    with closing(sqlite3.connect(path)) as conn:
        conn.executescript(SCHEMA)
        conn.executemany("INSERT INTO customers VALUES (?, ?)", CUSTOMERS)
        conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders)
        conn.commit()


if __name__ == "__main__":
    db_path = os.environ.get("DB_PATH", "data/sample.db")
    build(db_path)
    print(f"Built {db_path}")
