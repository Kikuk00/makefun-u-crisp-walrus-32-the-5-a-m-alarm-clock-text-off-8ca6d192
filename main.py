"""A smug little appliance recruits the fridge as a witness.

No snooze, no lecture: just a 5:04 promise made to the leftovers,
so staying in bed becomes a small act of public dishonesty.
"""

import os
from pathlib import Path

TEXT = "Morning! I already promised the fridge you'd be vertical by 5:04, so don't make me a liar in front of the leftovers."


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.endswith("."), TEXT
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
