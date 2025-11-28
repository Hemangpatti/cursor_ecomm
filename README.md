## E-commerce Sample Dataset

This repo contains a lightweight SQLite playground for an e-commerce domain. It lets you recreate the relational database from CSV seed files and run a ready-made query that prints each customer’s order history with line items.

### Contents
- `data/` – five normalized CSV exports (`users`, `products`, `orders`, `order_items`, `payments`).
- `load_ecom_db.py` – rebuilds `ecom.db`, creates tables, bulk-loads the CSVs.
- `run_order_history_query.py` – joins the tables to show customer order histories.
- `ecom.db` – SQLite database produced by the loader (safe to delete; the script will regenerate it).

### Requirements
- Python ≥ 3.10 (standard library only: `sqlite3`, `csv`, `pathlib`).
- SQLite CLI optional for ad-hoc inspection (`sqlite3 ecom.db`).

### Setup
1. **Install Python dependencies**  
   No external packages are needed.
2. **Recreate the database**  
   ```
   python load_ecom_db.py
   ```  
   The script drops any existing `ecom.db`, recreates all tables, validates the CSV inputs, and bulk inserts every record.

### Running the sample query
```
python run_order_history_query.py
```
Output format:
```
Rows: <count>
<user_id> | <customer_name> | <order_id> | <order_date> | <product_name> | qty=<quantity> | unit=<unit_price> | line_total=<line_total>
```
Use the script as a reference for building your own analytics queries—modify `QUERY` or copy the connection pattern.

### Custom exploration
- Inspect or tweak the CSVs in `data/` to model new scenarios, then rerun `load_ecom_db.py`.
- Connect any BI/SQL tool (DBeaver, Datasette, DuckDB, etc.) to `ecom.db` for richer analysis.
- Extend the schema by editing `TABLE_DEFINITIONS` and adding new CSV mappings in `load_ecom_db.py`.

### Troubleshooting
- **Missing CSV**: the loader raises `FileNotFoundError` if any expected CSV is absent.
- **Stale DB**: delete `ecom.db` or rerun the loader to refresh data after edits.
- **Encoding**: CSVs are read as UTF-8; ensure editors preserve that encoding.

### License
No explicit license has been provided. Treat this dataset and code as proprietary to its owner unless they state otherwise.

