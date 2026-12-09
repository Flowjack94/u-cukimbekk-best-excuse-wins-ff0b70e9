#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny excuse for missing a deadline.

The excuse is a single sentence, kept under the 140-character limit,
and written to /output/entry.txt as UTF-8.
"""

import os

# The excuse stays exactly as written above; only this comment was added.
EXCUSE = (
    "I finished it on time, but my laptop restarted to update, "
    "my backup drive joined in, and my cat sat on the router to supervise."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
