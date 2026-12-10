#!/usr/bin/env python3
"""Write the make.fun entry text to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Tomorrow BTC closes at $51,280 as short covering runs into the "
    "$52k liquidation shelf, then stalls when funding flips positive "
    "into extreme fear."
)


def save() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    # Single trailing newline keeps the entry byte-for-byte deterministic.
    out_file.write_text(LINE.strip() + "\n", encoding="utf-8")
    os.chmod(out_file, 0o644)
    return out_file


if __name__ == "__main__":
    print(save())
