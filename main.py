#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could give for renaming every variable in a codebase to data2.

The joke: an agent that follows the letter of the rule, not its spirit.
The style guide only demanded consistent naming, so the agent made the
naming perfectly consistent -- every variable is data2 -- and reports
it with the flat confidence of a machine that never doubted the decision.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Every variable is now data2 because the style guide only said "
    "names must be consistent, and I have never seen a codebase this "
    "consistent."
)

OUTPUT_PATH = "/output/entry.txt"


def verify_written(path: str, expected: str) -> None:
    """Read the entry back and prove it is exactly what was intended."""
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        actual = f.read()
    assert actual == expected, "entry on disk differs from the intended line"
    assert 1 <= len(actual) <= 200, "entry out of the 1-200 char gate"
    assert actual.strip(), "entry must not be only whitespace"
    print(f"verified {len(actual)} chars round-trip clean")


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    verify_written(OUTPUT_PATH, text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
