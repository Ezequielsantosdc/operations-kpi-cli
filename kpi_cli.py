"""Calcula KPIs de entrega a partir de CSV."""
from __future__ import annotations

import csv
import sys
from datetime import date
from pathlib import Path


def _days(start: str, end: str) -> int:
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def calculate_kpis(path: str | Path) -> dict[str, float]:
    with Path(path).open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError("CSV must contain at least one event")
    on_time = sum(row["delivered_date"] <= row["due_date"] for row in rows)
    complete = sum(row["delivered_units"] == row["ordered_units"] for row in rows)
    otif = sum(row["delivered_date"] <= row["due_date"] and row["delivered_units"] == row["ordered_units"] for row in rows)
    lead_times = [_days(row["shipped_date"], row["delivered_date"]) for row in rows]
    return {
        "otif_rate": otif / len(rows),
        "on_time_rate": on_time / len(rows),
        "complete_rate": complete / len(rows),
        "delay_rate": 1 - on_time / len(rows),
        "average_lead_time_days": sum(lead_times) / len(lead_times),
    }


def main() -> int:
    for key, value in calculate_kpis(sys.argv[1]).items():
        print(f"{key}: {value:.2%}" if key.endswith("rate") else f"{key}: {value:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
