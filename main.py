"""Empty mug, 3 PM: one text, for make.fun.

The mug texts its owner begging for a refill, in one
message of at most 160 characters.
"""
import os
from pathlib import Path

LINE = (
    "hey. it's your mug. 3pm, i'm bone-dry, you're typing like "
    "a zombie \u2014 refill me and i'll pretend this morning's "
    "spill never happened"
)
LIMIT = 160


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-empty line")
    if "3pm" not in LINE.lower() or "refill" not in LINE.lower():
        raise ValueError("the 3pm text must actually beg for a refill")
    if LINE != LINE.strip() or "  " in LINE:
        raise ValueError("text must be unpadded with single spaces")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {LIMIT}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
