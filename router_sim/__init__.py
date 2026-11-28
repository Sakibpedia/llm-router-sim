"""Compare routing policies against recorded provider outcomes, offline."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

__version__ = "0.1.0"


def summarise(records: list[dict]) -> dict:
    rows: dict[str, dict] = defaultdict(lambda: {"calls": 0, "ok": 0, "latency": 0.0})
    for record in records:
        row = rows[record["provider"]]
        row["calls"] += 1
        row["ok"] += 1 if record.get("ok", True) else 0
        row["latency"] += float(record.get("latency", 0.0))
    out = {}
    for name, row in rows.items():
        rate = row["ok"] / row["calls"]
        avg = row["latency"] / row["calls"]
        out[name] = {
            "calls": row["calls"],
            "success_rate": round(rate, 4),
            "avg_latency": round(avg, 4),
            "score": round(rate - avg / 1000, 4),
        }
    return dict(sorted(out.items()))


def compare(records: list[dict], policies: tuple[str, ...] = ("priority", "latency", "balanced")) -> dict:
    stats = summarise(records)
    results = {}
    for policy in policies:
        if policy == "priority":
            ranked = sorted(stats, key=lambda n: (-stats[n]["success_rate"], n))
        elif policy == "latency":
            ranked = sorted(stats, key=lambda n: (stats[n]["avg_latency"], n))
        elif policy == "balanced":
            ranked = sorted(stats, key=lambda n: (-stats[n]["score"], n))
        else:
            raise ValueError(f"unknown policy: {policy}")
        results[policy] = {
            "order": ranked,
            "expected_success_rate": round(sum(stats[n]["success_rate"] for n in ranked) / len(ranked), 4) if ranked else 0,
        }
    return results


def load_records(path: str | Path) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
