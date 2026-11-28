import json
import tempfile
import unittest
from pathlib import Path

from router_sim import compare, load_records, summarise
from router_sim.cli import main


RECORDS = [
    {"provider": "slow", "ok": True, "latency": 500},
    {"provider": "slow", "ok": True, "latency": 400},
    {"provider": "fast", "ok": False, "latency": 10},
    {"provider": "fast", "ok": True, "latency": 20},
]


class SimTests(unittest.TestCase):
    def test_summarise(self):
        stats = summarise(RECORDS)
        self.assertEqual(stats["slow"]["success_rate"], 1.0)
        self.assertEqual(stats["fast"]["success_rate"], 0.5)
        self.assertEqual(stats["fast"]["avg_latency"], 15)

    def test_compare_orders(self):
        result = compare(RECORDS)
        self.assertEqual(result["priority"]["order"][0], "slow")
        self.assertEqual(result["latency"]["order"][0], "fast")
        self.assertIn("balanced", result)

    def test_bad_policy(self):
        with self.assertRaises(ValueError):
            compare(RECORDS, ("nope",))

    def test_load_and_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            path.write_text("\n".join(json.dumps(r) for r in RECORDS), encoding="utf-8")
            self.assertEqual(len(load_records(path)), 4)
            self.assertEqual(main(["compare", str(path)]), 0)


if __name__ == "__main__":
    unittest.main()
