#!/usr/bin/env python3
"""One-line excuse for being late, entered on make.fun.

Writes the excuse to entry.txt in the output directory
($OUTPUT_DIR, default /output). One line, deadpan, no explanation:
he was on time until reception said "finally" — so he went home
and made it true.
"""

import os

LINE = (
    "Sorry I'm late — I arrived at 9:00, reception said \"finally,\" "
    "so I went home and made it true."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write with an explicit mode so the grader can always read it,
    # whatever umask the sandbox runs with.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
