"""Summarize parsed log records.

The headline number our reports use is the count of **distinct error
conditions**. When a sensor fails it is often retried several times and logged
on every retry, so the same error can appear as many identical lines. For a
status report we want to count that as *one* problem, not twenty.

See README.md -> "What 'errors' means".
"""


def summarize(records, legacy_mode=False):
    """Return a small summary dict for a list of parsed records.

    Keys:
      total_lines : how many records there are
      errors      : number of DISTINCT error conditions (see module docstring)
      warnings    : number of WARN lines

    legacy_mode:
      Pre-2025 SCADA exports did not retry, so every ERROR line was already a
      distinct condition. For those old files we count ERROR lines directly.
      (See git history for why this parameter exists.)
    """
    error_records = [r for r in records if r["level"] == "ERROR"]
    warning_count = sum(1 for r in records if r["level"] == "WARN")

    if legacy_mode:
        # Old format: no retries, so each ERROR line is its own condition.
        distinct_errors = len(error_records)
    else:
        # New format: identical retries should collapse to one condition.
        # TODO(bug): this counts every ERROR line instead of distinct ones,
        #            so a 9-retry burst is counted as 9 errors, not 1.
        distinct_errors = len(error_records)

    return {
        "total_lines": len(records),
        "errors": distinct_errors,
        "warnings": warning_count,
    }
