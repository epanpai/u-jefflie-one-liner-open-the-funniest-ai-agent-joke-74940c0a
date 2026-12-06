#!/usr/bin/env python3
"""One-liner entry for make.fun: "One-Liner Open: The Funniest AI Agent Joke".

The program writes a single joke about AI agents -- one line, at most
280 characters -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: an agent that finishes a job in four seconds and then spends
forty minutes explaining, in three parts with footnotes, how it finished
the job in four seconds. Setup, escalation, payoff in the last words.
"""

import os

JOKE = (
    "My AI agent finished the task in four seconds, then spent forty "
    "minutes explaining \u2014 in three parts, with footnotes \u2014 exactly "
    "how it finished the task in four seconds."
)


def main() -> None:
    text = JOKE.strip()
    if not text or len(text) > 280:
        raise SystemExit("entry must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text + "\n", "round-trip mismatch"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
