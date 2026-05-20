# efla-logtool — Claude Code workshop project

A tiny, **synthetic** toolkit for parsing and summarizing project logs, used in the EFLA
Claude Code workshop. There is no real data here — all logs and projects are made up.

## Commands
- Run the tests: `pytest` (from the repo root)
- Run the mock API: `python -m logtool.api` → http://127.0.0.1:8765

## Layout
- `logtool/parser.py` — `parse_log()` turns a log file into records
- `logtool/summary.py` — `summarize()` counts errors and warnings
- `logtool/api.py` — a small mock "project" API (stands in for an internal system)
- `data/` — sample synthetic logs
- `tests/` — pytest tests

## Conventions
- **What "errors" means:** the summary counts **distinct error conditions**, not raw log
  lines. A failure that is retried and logged 9 times is **one** error, not nine.
- Keep functions small and readable, with a short comment at the top.
- Python standard library only (plus `pytest` for tests).

## Responsible use
- This repo is synthetic on purpose. **Never paste real client or confidential data** into
  Claude. If you adapt this to your own work later, keep that rule.
