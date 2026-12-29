"""Safe SQLite search example using parameterized SQL only."""
import sqlite3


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
    # In-memory DB keeps each demonstration run isolated and repeatable.
    with sqlite3.connect(":memory:") as connection:
        create_database(connection)
        term = input("Search products: ")
        print({"query": term, "results": search_products(connection, term)})


if __name__ == "__main__":
    main()
