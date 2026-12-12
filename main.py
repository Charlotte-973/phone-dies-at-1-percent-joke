#!/usr/bin/env python3
"""Write the one-line joke entry for the Phone Dies at 1% contest."""

import os

LINE = "At 1% I typed 'b' for bye and trusted you to grieve the other two letters correctly."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
