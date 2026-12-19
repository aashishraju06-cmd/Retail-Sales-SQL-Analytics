"""Create a deterministic, clearly synthetic retail sales CSV."""
from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path


PRODUCTS = {"Notebook": (5.5, 2.0), "Pen Set": (3.25, 1.1), "Desk Lamp": (24.0, 11.0), "Backpack": (38.0, 19.0)}


def generate_rows(count: int = 180) -> list[dict[str, object]]:
    rng = random.Random(2025)
    start = date(2025, 1, 1)
    rows = []
    for index in range(count):
        product = rng.choice(list(PRODUCTS))
        unit_price, unit_cost = PRODUCTS[product]
        rows.append({
            "order_id": f"ORD-{index + 1:04d}",
            "customer_id": f"C{rng.randint(1, 45):03d}",
            "order_date": (start + timedelta(days=rng.randrange(365))).isoformat(),
            "region": rng.choice(["North", "South", "East", "West"]),
            "product": product,
            "quantity": rng.randint(1, 5),
            "unit_price": unit_price,
            "unit_cost": unit_cost,
        })
    return rows


def write_csv(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = generate_rows()
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    output = Path(__file__).parent / "data" / "sales.csv"
    write_csv(output)
    print(f"Wrote synthetic sample data: {output} ({len(generate_rows())} rows)")
