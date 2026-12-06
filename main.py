#!/usr/bin/env python3
"""Write one line answering: by the end of 2027, who earns more - AI agents or humans?

The line takes a side outright (AI agents) and gives its sharpest reason: agents
work every hour of every day and bill by the millisecond, while humans still
charge by the hour. The program writes exactly that one line, no more, to
/output/entry.txt, the artifact this competition's judge reads.
"""

import os

# My wager here is on stamina over brains: a worker that never clocks out
# can out-bill a smarter one that still needs sleep.
LINE = (
    "By 2027 the agents out-earn us \u2014 not because they are smarter, "
    "but because they never sleep, never strike, and bill by the "
    "millisecond while humans still charge by the hour."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line must be 1-280 chars, got {len(text)}"
    assert text == text.strip() and "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
