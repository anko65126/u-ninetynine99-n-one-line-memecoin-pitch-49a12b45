"""One-Line Memecoin Pitch entry.

Emits the pitch line to /output/entry.txt.
"""

import os

COIN_NAME = "$SECONDCOFFEE"
PITCH = (
    "the first coin backed by the 9 minutes between your first cup "
    "and the moment you believe in yourself again"
)


def build_line():
    return f"Introducing {COIN_NAME}: {PITCH}."


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(build_line() + "\n")


if __name__ == "__main__":
    main()
