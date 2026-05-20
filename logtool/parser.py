"""Read a log file into simple records.

Each log line looks like:

    2026-06-15 09:14:01 ERROR PLC.PUMP3.Pressure sensor read timeout
    |---- timestamp ----| level |---- tag -------| |--- message ---|

`parse_log` turns each line into a dict so the rest of the toolkit can work
with structured data instead of raw text.
"""

from pathlib import Path


def parse_log(path):
    """Parse a log file and return a list of record dicts.

    A record is: {"timestamp": str, "level": str, "tag": str, "message": str}

    Blank lines and lines that don't have at least a timestamp, level, tag and
    message are skipped (kept simple on purpose).
    """
    records = []
    for raw_line in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        # tokens: [date, time, LEVEL, TAG, ...message words...]
        tokens = line.split()
        if len(tokens) < 5:
            continue

        timestamp = f"{tokens[0]} {tokens[1]}"
        level = tokens[2]
        tag = tokens[3]
        message = " ".join(tokens[4:])

        records.append(
            {
                "timestamp": timestamp,
                "level": level,
                "tag": tag,
                "message": message,
            }
        )
    return records
