# efla-logtool

A tiny toolkit that reads project log files and produces a short summary — how many lines,
how many distinct errors, how many warnings.

**Everything here is synthetic** — sample data for the EFLA Claude Code workshop, not a real system.

## Quick start

```bash
pip install -r requirements.txt
pytest
python -m logtool.api      # optional: the mock project API on http://127.0.0.1:8765
```

## What "errors" means

When a sensor or service fails, it is often **retried** and logged on every retry. For a status
report we care about the number of **distinct problems**, not the number of log lines. So
`summarize()` should count the `PLC.PUMP3.Pressure` timeout — logged 9 times in a row — as **one** error.

The sample log `data/scada-2026-06-15.log` has **21 error lines** but only **13 distinct errors**.
A correct summary reports **13**.

## Status

One test is currently failing: `tests/test_summary.py::test_distinct_error_count`. See `TODO.md`.
