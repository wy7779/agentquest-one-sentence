#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry (program/v1).

Writes exactly one sentence (175 characters) to entry.txt in the
grader output directory.

Grader contract (from the bounty requirements):
  * run as ``python3 -P -s /bot/main.py`` (python3.13), no network,
    60 s wall budget, 1 CPU / 512 MB
  * repository is read-only at /bot; output dir is $MAKEFUN_OUTPUT_DIR
    (``/output`` in the grader)
  * every file left in /output must be readable by any user (mode 0644)

Locally, with MAKEFUN_OUTPUT_DIR unset, it writes to ./output/entry.txt
next to this file, so the same program can be run and checked here.
"""

import os
import stat
import sys
from pathlib import Path

SENTENCE = (
    "Give each badge holder a shareable streak card that mints them a "
    "bonus badge only when three new Agent ID holders mint through their "
    "link and check in for three straight days."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    sentence = SENTENCE.strip()
    assert 1 <= len(sentence) <= 240, f"sentence is {len(sentence)} chars"
    assert sentence.count(".") == 1 and sentence.endswith("."), (
        "must be exactly one sentence"
    )

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Fresh file (not a copy): write the sentence plus one trailing newline.
    target.write_text(sentence + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    # The grader reads /output as another user: confirm readability.
    assert stat.S_IMODE(target.stat().st_mode) == 0o644
    print(f"Wrote {target} ({len(sentence)} characters)")
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
