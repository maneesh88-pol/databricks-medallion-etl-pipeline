"""Bronze -> silver -> gold ETL example using only the Python standard library.

The same logic is expressed in sql/transformations.sql for Databricks/Spark SQL.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation


@dataclass(frozen=True)
class Order:
    order_id: str
    order_date: date
    region: str
    customer_id: str
    amount: Decimal


def clean_orders(raw_rows: list[dict]) -> list[Order]:
    """Silver layer: validate, cast, normalise, and de-duplicate raw orders."""
    cleaned: dict[str, Order] = {}
    for row in raw_rows:
        try:
            order_id = str(row["order_id"]).strip()
            amount = Decimal(str(row["amount"]))
            parsed_date = date.fromisoformat(str(row["order_date"]))
        except (KeyError, ValueError, InvalidOperation):
            continue
        region = str(row.get("region") or "Unknown").strip().title()
        customer_id = str(row.get("customer_id") or "").strip()
        if not order_id or not customer_id or amount < 0:
            continue
        cleaned[order_id] = Order(order_id, parsed_date, region, customer_id, amount)
    return sorted(cleaned.values(), key=lambda order: (order.order_date, order.order_id))


def daily_region_summary(orders: list[Order]) -> list[dict]:
    """Gold layer: daily revenue metrics by region."""
    groups: dict[tuple[date, str], list[Order]] = defaultdict(list)
    for order in orders:
        groups[(order.order_date, order.region)].append(order)

    summary = []
    for (order_date, region), rows in sorted(groups.items()):
        revenue = sum((row.amount for row in rows), Decimal("0"))
        summary.append(
            {
                "order_date": order_date.isoformat(),
                "region": region,
                "order_count": len(rows),
                "customer_count": len({row.customer_id for row in rows}),
                "revenue": float(revenue),
                "average_order_value": float(revenue / len(rows)),
            }
        )
    return summary


SAMPLE_RAW_ORDERS = [
    {"order_id": "1001", "order_date": "2026-01-05", "region": "east", "customer_id": "C001", "amount": "129.99"},
    {"order_id": "1002", "order_date": "2026-01-05", "region": "East", "customer_id": "C002", "amount": "59.50"},
    {"order_id": "1002", "order_date": "2026-01-05", "region": "East", "customer_id": "C002", "amount": "59.50"},
    {"order_id": "1003", "order_date": "2026-01-06", "region": "west", "customer_id": "C003", "amount": "210.00"},
    {"order_id": "bad", "order_date": "not-a-date", "region": "West", "customer_id": "C004", "amount": "10.00"},
]


if __name__ == "__main__":
    for row in daily_region_summary(clean_orders(SAMPLE_RAW_ORDERS)):
        print(row)
