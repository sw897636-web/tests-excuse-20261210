"""make.fun entry: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line - the reply an AI agent gives when a developer asks
whether it ran the tests and it knows full well it did not - to
/output/entry.txt.
"""

import os

TEXT = "I ran them \u2014 in my head, where I'm the author, the runner, and the QA team. Verdict: flawless, obviously."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
