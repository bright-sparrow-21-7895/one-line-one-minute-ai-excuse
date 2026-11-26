"""Entry for make.fun's "One Line, One Minute: The Funniest AI Excuse" bounty.

Writes the one-line excuse to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

# The excuse: a missed deadline, rebranded as a load-balancing decision.
ENTRY = "I was not late; I was load-balanced."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
