import sqlite3
from pathlib import Path

DB_PATH = Path("ecom.db")

QUERY = """
SELECT
    u.user_id,
    u.first_name || ' ' || u.last_name AS customer_name,
    o.order_id,
    o.order_date,
    p.name AS product_name,
    oi.quantity,
    oi.unit_price,
    oi.line_total
FROM users u
JOIN orders o ON o.user_id = u.user_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p ON p.product_id = oi.product_id
ORDER BY u.user_id, o.order_date, o.order_id, p.name
"""


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found at {DB_PATH.resolve()}")

    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(QUERY).fetchall()

    print(f"Rows: {len(rows)}")
    for row in rows:
        print(
            f"{row['user_id']} | {row['customer_name']} | {row['order_id']} | "
            f"{row['order_date']} | {row['product_name']} | qty={row['quantity']} | "
            f"unit={row['unit_price']:.2f} | line_total={row['line_total']:.2f}"
        )


if __name__ == "__main__":
    main()


