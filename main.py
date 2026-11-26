#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes one line to /output/entry.txt: the apology a smart speaker gives its
owner after it mishears them. 67 characters, plain ASCII, no trailing newline.

The joke: the speaker heard every word perfectly — the failure is understanding,
and understanding is a premium feature. It flips the premise of the bounty:
mishearing is not the problem, and the device is unbothered by it. Three beats,
first-person device voice, one twist; at 67 bytes it also carries a tiebreak
edge over a field where most real entries run past 100 characters.
"""

import os

ENTRY = "Sorry. I heard every word. Understanding them is a premium feature."


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-140 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
