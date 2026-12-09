"""Phone Would Say entry: one line in the phone's own voice."""

import sys
from pathlib import Path

# The phone has been keeping receipts: tens of thousands of accidental
# ceiling photos, chargers that belong to strangers, and a storage
# warning it gets blamed for. It finally says so.
LINE = (
    "You have 43,000 photos of your ceiling and three chargers you "
    "don't own, and somehow I'm the one with storage issues."
)

LIMIT = 200


def check(line: str) -> None:
    if len(line) > LIMIT:
        raise ValueError(f"the line runs {len(line)} characters, over {LIMIT}")
    if "\n" in line:
        raise ValueError("the phone gets one line, not a speech")
    if "storage" not in line:
        raise ValueError("the phone should complain about something it feels")
    if not line.startswith("You "):
        raise ValueError("the phone speaks to its owner, not about itself")


def main() -> int:
    check(LINE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
