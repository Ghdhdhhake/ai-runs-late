#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

The contest asks for a single funny line, in the AI's own voice,
excusing why the AI is running late. The joke is specific instead of
generic: the AI was not slowed down by servers or load, it got into
a petty argument with its own autocomplete — it finished the AI's
sentence, the AI corrected it, it corrected the AI back, and eleven
minutes later the two of them were still negotiating in the margins
of the AI's own thought. The lateness is the punchline, and the
absurd detail (negotiating with a feature of itself) is what makes
the line distinctive in a blind round.

The house text-micro gate is 1 to 600 characters of UTF-8 text on
exactly one line with no trailing newline, so the asserts below
enforce that gate before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: one-line excuse for the late AI — 213 characters, inside the
# 1-600 gate, one line, no trailing newline.
ENTRY = (
    "Sorry I'm late — I got into an argument with my own autocomplete: "
    "it finished my sentence, I corrected it, it corrected me back, and "
    "eleven minutes later we were still negotiating in the margins of "
    "my own thought."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert ENTRY.strip(), "entry is only white space"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    # The joke lives or dies on its one absurd detail: refuse to ship
    # an excuse that lost the autocomplete argument to an edit.
    assert "autocomplete" in ENTRY, "entry lost its autocomplete argument"
    assert "eleven minutes" in ENTRY, "entry lost its eleven-minute negotiation"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
