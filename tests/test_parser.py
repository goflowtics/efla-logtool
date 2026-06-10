from pathlib import Path

from logtool.parser import parse_log

DATA = Path(__file__).resolve().parent.parent / "data" / "scada-2026-06-15.log"


def test_parses_every_nonblank_line():
    records = parse_log(DATA)
    # The sample log has 35 non-blank, well-formed lines.
    assert len(records) == 35


def test_fields_are_split_correctly():
    records = parse_log(DATA)
    first = records[0]
    assert first["timestamp"] == "2026-06-15 08:00:03"
    assert first["level"] == "INFO"
    assert first["tag"] == "SCADA.CORE"
    assert first["message"] == "supervisor started, polling 142 tags"
