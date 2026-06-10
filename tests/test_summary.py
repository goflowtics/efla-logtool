from pathlib import Path

from logtool.parser import parse_log
from logtool.summary import summarize

DATA = Path(__file__).resolve().parent.parent / "data" / "scada-2026-06-15.log"


def test_counts_error_lines():
    """There are 21 ERROR *lines* in the sample log."""
    records = parse_log(DATA)
    error_lines = [r for r in records if r["level"] == "ERROR"]
    assert len(error_lines) == 21


def test_distinct_error_count():
    """The summary should report DISTINCT error conditions, not raw lines.

    The PLC.PUMP3.Pressure timeout is logged 9 times (one failure, retried),
    so the 21 error lines represent only 13 distinct problems. This is the
    number that goes into a status report.
    """
    records = parse_log(DATA)
    summary = summarize(records)
    assert summary["errors"] == 13
