"""CLI for the offline router simulator."""

from __future__ import annotations

import argparse
import json

from . import compare, load_records, summarise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="llm-router-sim")
    parser.add_argument("command", choices=["stats", "compare"])
    parser.add_argument("log", help="JSONL records with provider, ok and latency")
    args = parser.parse_args(argv)
    records = load_records(args.log)
    result = summarise(records) if args.command == "stats" else compare(records)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
