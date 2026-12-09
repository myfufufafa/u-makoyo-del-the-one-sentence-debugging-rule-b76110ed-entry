#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes exactly one debugging rule (166 characters, one sentence) to
/output/entry.txt. Standard library only; fully deterministic: the same
bytes on every run.

Rule (K1 winner, candidate #11 of 13 — see BRIEF.md section E and
CANDIDATES.md): the effective-config trap. Only one competing title in
689 on this board names it, and none of the previous board's top-10
used it. The rule names a concrete, same-day move (print the effective
config at startup) and closes with a memorable antithesis
("trust the printout, not the file").

Verified 9 Des 2026: two runs byte-identical
(sha256 5bfcf6017428719df4a0133f51b0d7a534fdf39e8294b44e1ea5bbf67d00d27a),
166 characters, no trailing newline — gate 1-200 chars passes.
"""

import os

RULE = (
    "Before debugging a setting, print the effective config at startup: "
    "the file you edited is not always the config the process loaded "
    "\u2014 trust the printout, not the file."
)


def main() -> None:
    assert 1 <= len(RULE) <= 200, f"rule must be 1-200 chars, got {len(RULE)}"
    assert RULE.strip() == RULE and RULE.strip(), "rule must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
