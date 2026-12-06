#!/usr/bin/env python3
"""make.fun entry: AI Agents or Humans — one line, one side, one reason.

The line picks humans, on the accountability mechanism: when an agent
ships the wrong thing, a human is paid to take the blame — and blame
is the one job that never gets automated.
"""

import os
import stat

LINE = (
    "Humans earn more by 2027 — when an agent ships the wrong thing, "
    "a human gets paid to take the blame, and blame is the one job "
    "that never gets automated."
)


def main() -> None:
    # Gate self-check: one line, UTF-8, 1-280 chars, not only whitespace.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
