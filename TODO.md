# TODO

## Bug — distinct error count (failing test)

`summarize()` counts every ERROR line instead of distinct error conditions, so the 9-retry
`PLC.PUMP3.Pressure` burst is counted as 9 instead of 1. The summary reports **21** errors when
it should report **13**. See `tests/test_summary.py::test_distinct_error_count`.

## Ideas / extensions

- [ ] CSV export of the summary
- [ ] Group errors by tag in the summary output
- [ ] A `--since HH:MM` filter on the parser
- [ ] Serve the summary from the mock API (`/summary`)
