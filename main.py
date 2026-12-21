#!/usr/bin/env python3
"""Wi-Fi dies backup plan. Writes one sentence to /output/entry.txt."""

import os

LINE = (
    "Wi-Fi dies at 9:40, I'm at 4B's door by 9:43 with two mugs, "
    "pretending I came to be neighbourly and not to steal their password again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "chars, limit 240")


if __name__ == "__main__":
    main()
