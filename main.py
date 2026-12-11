"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 characters) to /output/entry.txt: the funniest
last words of a laptop dying at 1% battery with a flickering screen.

The joke: the laptop burns its very last 1% of battery on the sentence
itself. Meta, immediate, unmistakably a dying machine's voice — no
charger, no unsaved work, no light at the end of the tunnel.
"""

import os

LINE = "I have 1% left and I'm wasting it on this sentence."


def validate(line: str) -> None:
    """The gate: UTF-8 text, 1-120 chars, one non-blank line."""
    if not 1 <= len(line) <= 120:
        raise SystemExit("entry line must be 1-120 characters")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line with no edge whitespace")
    if not line.endswith((".", "!", "?")):
        raise SystemExit("entry must be one complete sentence")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
