"""Load the sample CSV into SQLite and run the documented SQL analysis."""
from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent


def create_database(csv_path: Path, connection: sqlite3.Connection) -> None:
    connection.execute("""CREATE TABLE sales (
        order_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL, order_date TEXT NOT NULL,
        region TEXT NOT NULL, product TEXT NOT NULL, quantity INTEGER NOT NULL,
        unit_price REAL NOT NULL, unit_cost REAL NOT NULL
    )""")
    with csv_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    connection.executemany(
        "INSERT INTO sales VALUES (:order_id,:customer_id,:order_date,:region,:product,:quantity,:unit_price,:unit_cost)",
        rows,
    )


def run_monthly_analysis(connection: sqlite3.Connection) -> list[tuple]:
    sql = (ROOT / "analysis.sql").read_text(encoding="utf-8").split("-- Product ranking")[0]
    return connection.execute(sql).fetchall()


def main() -> None:
    data_path = ROOT / "data" / "sales.csv"
    if not data_path.exists():
        from generate_data import write_csv
        write_csv(data_path)
    with sqlite3.connect(":memory:") as connection:
        create_database(data_path, connection)
        print("month | orders | revenue | gross profit | revenue change %")
        for row in run_monthly_analysis(connection):
            print(" | ".join("—" if value is None else str(value) for value in row))
        print(f"\nLoaded {connection.execute('SELECT COUNT(*) FROM sales').fetchone()[0]} synthetic orders.")


if __name__ == "__main__":
    main()
