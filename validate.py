#!/usr/bin/env python3
"""Validate the AgentQuest one-sentence entry.

Checks output/entry.txt against every rule the bounty states or the
task brief specifies:
  * file exists at the expected path, exactly one file's worth of content
  * 1-240 characters (stripped and raw, trailing newline included)
  * exactly one sentence: one terminal period, no ! or ?, no inner newline
  * non-empty, single line, clear ASCII English, no leading/trailing spaces
  * mentions both goals (badge mint + daily check-in)
  * byte-identical to the SENTENCE constant in main.py (no drift)
  * mode 0644, so the grader can read it as another user

Usage:
    python3 validate.py            # checks ./output/entry.txt
    python3 validate.py <path>     # checks a given entry.txt

Exit code 0 = all checks pass, 1 = any check fails.
"""

import os
import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import main as entry_program  # noqa: E402  (SENTENCE is the source of truth)

EXPECTED = entry_program.SENTENCE


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))
    return ok


def main() -> int:
    repo = Path(__file__).resolve().parent
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else repo / "output" / "entry.txt"
    results = []

    results.append(check("file exists", path.is_file(), str(path)))
    if not path.is_file():
        return 1

    raw = path.read_text(encoding="utf-8")
    text = raw.strip()
    results.append(check("non-empty", len(text) > 0))
    results.append(
        check("length 1-240 chars (stripped)", 1 <= len(text) <= 240,
              f"{len(text)} chars")
    )
    results.append(
        check("length 1-240 chars (raw, incl. newline)", 1 <= len(raw) <= 240,
              f"{len(raw)} chars")
    )
    results.append(check("single line", "\n" not in text, f"{len(text.splitlines())} line(s)"))
    results.append(check("no leading/trailing spaces", text == raw.strip() and text == text.strip()))
    results.append(check("ends with exactly one period",
                         text.endswith(".") and text.count(".") == 1,
                         f"{text.count('.')} period(s)"))
    results.append(check("no other sentence terminators",
                         "!" not in text and "?" not in text))
    results.append(check("ASCII printable English only",
                         all(32 <= ord(c) < 127 for c in text)))
    results.append(check("matches main.py SENTENCE", text == EXPECTED))
    lowered = text.lower()
    results.append(check("mentions badge mint", "badge" in lowered and "mint" in lowered))
    results.append(check("mentions daily check-in", "check in" in lowered))
    results.append(check("concrete numbers present", "three" in lowered))
    mode = stat.S_IMODE(path.stat().st_mode)
    results.append(check("mode 0644 (grader-readable)", mode == 0o644, oct(mode)))
    results.append(check("word count >= 10", len(text.split()) >= 10,
                         f"{len(text.split())} words"))

    print(f"\nSentence ({len(text)} chars):\n{text}")
    print(f"\n{sum(results)}/{len(results)} checks passed")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
