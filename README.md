# llm-router-sim

Compare routing policies against recorded provider outcomes without making a single network call.

```bash
llm-router-sim stats records.jsonl
llm-router-sim compare records.jsonl
```

Each JSONL line needs `provider`, `ok` and `latency`. The tool ranks providers under three policies — `priority` (success rate), `latency` (fastest first) and `balanced` (success rate minus normalised latency) — and prints the resulting order.

As a library: `from router_sim import compare, summarise`.

`python -m unittest discover -s tests` — 4 tests. MIT licensed.
