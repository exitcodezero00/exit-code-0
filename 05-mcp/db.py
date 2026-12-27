import sqlite3
from contextlib import closing
from pathlib import Path

DB = Path(__file__).with_name("expenses.db")


def query(sql, *args):
    """Run a query on a read-only connection."""
    with closing(sqlite3.connect(f"{DB.as_uri()}?mode=ro", uri=True)) as db:
        return db.execute(sql, args).fetchall()
