import sqlite3
import unittest

from generate_data import generate_rows
from run_analysis import create_database, run_monthly_analysis


class RetailSqlTests(unittest.TestCase):
    def test_generated_sales_are_repeatable_and_valid(self):
        rows = generate_rows(12)
        self.assertEqual(rows, generate_rows(12))
        self.assertEqual(len(rows), 12)
        self.assertTrue(all(row["quantity"] > 0 for row in rows))

    def test_sql_pipeline_returns_monthly_revenue(self):
        rows = [
            {"order_id": "1", "customer_id": "C1", "order_date": "2025-01-01", "region": "North", "product": "Notebook", "quantity": "2", "unit_price": "5", "unit_cost": "2"},
            {"order_id": "2", "customer_id": "C2", "order_date": "2025-02-01", "region": "South", "product": "Pen Set", "quantity": "4", "unit_price": "3", "unit_cost": "1"},
        ]
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sales.csv"
            import csv
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            with sqlite3.connect(":memory:") as connection:
                create_database(path, connection)
                result = run_monthly_analysis(connection)
        self.assertEqual([row[2] for row in result], [10.0, 12.0])
        self.assertEqual(result[1][4], 20.0)


if __name__ == "__main__":
    unittest.main()
