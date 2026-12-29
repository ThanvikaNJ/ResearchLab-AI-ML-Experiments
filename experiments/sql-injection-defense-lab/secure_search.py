"""Safe SQLite search example using parameterized SQL only.

This educational module never constructs SQL from user-controlled strings.
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("sample.db")


def create_database(connection: sqlite3.Connection) -> None:
    connection.execute(
        "CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT NOT NULL)"
    )
    connection.executemany(
        "INSERT INTO products(name) VALUES (?)",
        [("Notebook",), ("Laptop",), ("Security Handbook",)],
    )
    connection.commit()


def search_products(connection: sqlite3.Connection, term: str) -> list[str]:
    """Search product names safely; input is always bound as a parameter."""
    rows = connection.execute(
        "SELECT name FROM products WHERE name LIKE ? ORDER BY id",
        (f"%{term}%",),
    ).fetchall()
    return [row[0] for row in rows]


def main() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        create_database(connection)
        term = input("Search products: ")
        print({"query": term, "results": search_products(connection, term)})


if __name__ == "__main__":
    main()
