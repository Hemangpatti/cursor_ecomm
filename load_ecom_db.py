import csv
import sqlite3
from pathlib import Path

DB_PATH = Path("ecom.db")
DATA_DIR = Path("data")

TABLE_DEFINITIONS = {
    "users": """
        CREATE TABLE IF NOT EXISTS users (
            user_id TEXT PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            signup_date TEXT,
            loyalty_tier TEXT
        )
    """,
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT,
            price REAL,
            stock_qty INTEGER,
            status TEXT,
            created_at TEXT
        )
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            order_date TEXT,
            status TEXT,
            subtotal REAL,
            shipping_fee REAL,
            total REAL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER,
            unit_price REAL,
            line_total REAL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """,
    "payments": """
        CREATE TABLE IF NOT EXISTS payments (
            payment_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            user_id TEXT NOT NULL,
            payment_date TEXT,
            method TEXT,
            amount REAL,
            status TEXT,
            transaction_ref TEXT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """,
}


TABLE_TO_FILE = {
    "users": DATA_DIR / "users.csv",
    "products": DATA_DIR / "products.csv",
    "orders": DATA_DIR / "orders.csv",
    "order_items": DATA_DIR / "order_items.csv",
    "payments": DATA_DIR / "payments.csv",
}


def create_tables(conn: sqlite3.Connection) -> None:
    """Create tables defined in TABLE_DEFINITIONS."""
    cursor = conn.cursor()
    for ddl in TABLE_DEFINITIONS.values():
        cursor.execute(ddl)
    conn.commit()


def load_csv_into_table(conn: sqlite3.Connection, table: str, csv_path: Path) -> None:
    if not csv_path.exists():
        raise FileNotFoundError(f"Missing data file: {csv_path}")

    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if not rows:
            return

        columns = reader.fieldnames
        placeholders = ",".join(["?"] * len(columns))
        insert_sql = f"INSERT OR REPLACE INTO {table} ({','.join(columns)}) VALUES ({placeholders})"

        values = [
            tuple(row[col] for col in columns)
            for row in rows
        ]

    conn.executemany(insert_sql, values)
    conn.commit()


def main() -> None:
    DB_PATH.unlink(missing_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        create_tables(conn)
        for table, csv_path in TABLE_TO_FILE.items():
            load_csv_into_table(conn, table, csv_path)
    print(f"Database created at {DB_PATH.resolve()}")


if __name__ == "__main__":
    main()

