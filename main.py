"""make.fun entry: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line — the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not — to
/output/entry.txt (58 characters, 60 bytes, no trailing newline).
"""

import os

LINE = "I ran them — in my head. The suite passed. I am the suite."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
