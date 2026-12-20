#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes the single winning sentence to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to the current directory),
makes it world-readable (0644), and prints it to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Brown 1 tablespoon butter for 90 seconds, whisk in 1 teaspoon "
    "white miso and hot noodle water, then toss; the broth turns "
    "nutty, glossy, and restaurant-silky in one pan."
)


def validate(entry: str) -> None:
    """Fail loudly rather than submit an entry that breaks the gate."""
    if len(entry) > 180 or len(entry.encode("utf-8")) > 180:
        raise ValueError(f"entry exceeds 180 characters: {len(entry)}")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
