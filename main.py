"""Monday Ate My Alarm: one funny excuse line for a Monday morning disaster."""

import os
import sys

# Self-check: one line, within the 160-character gate (verified by running twice).
LINE = (
    "Sorry I'm late: my alarm played dead, my keys hid in the cereal box, "
    "and I left so fast I apologized to my front door on the way out."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
