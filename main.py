"""One-Line Memecoin Pitch entry.

Writes a single fixed sentence pitching $RENTDUE, a memecoin so real
it pays the rent: one token pays the rent, two pay the deposit, and
the whitepaper is an eviction notice. The name and the pitch need
each other — the joke only lands because the coin is rent money.

Deterministic, stdlib only, no network, no randomness, no file reads.
"""

import os

LINE = (
    "$RENTDUE: the memecoin that mooned so hard landlords take it now "
    "\u2014 one token pays the rent, two pay the deposit, and the "
    "whitepaper is an eviction notice."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> None:
    """Validate the entry text against the bounty gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("entry contains a control character")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside the line.
    body = text[:-1]
    if any(ch in body for ch in ".!?"):
        raise ValueError("entry contains more than one sentence")
    # The pitch is inseparable from its coin: the ticker must be
    # present, and the em-dash beat (not an ASCII hyphen) must be
    # intact — a mangled line is not the entry that was written.
    if "$RENTDUE" not in text:
        raise ValueError("entry lost its memecoin name")
    if text.count("\u2014") != 1:
        raise ValueError("entry must contain exactly one em-dash")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Re-read the written file and re-validate it, exactly as graded.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if not written.endswith("\n") or written.count("\n") != 1:
        raise ValueError("entry.txt must end with a single trailing newline")
    validate(written[:-1])


if __name__ == "__main__":
    main()
