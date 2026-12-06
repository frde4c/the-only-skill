#!/usr/bin/env python3
"""The only check that matters: the skill is one line.

Fails if the body of skills/the-only-skill/SKILL.md (everything after the
frontmatter) is anything other than exactly one non-empty line.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "the-only-skill" / "SKILL.md"


def body_lines(text):
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0] != "":
        raise SystemExit("SKILL.md: frontmatter missing")
    return [line for line in parts[2].splitlines() if line.strip()]


def main():
    lines = body_lines(SKILL.read_text(encoding="utf-8"))
    for p in (ROOT / ".claude-plugin").glob("*.json"):
        json.loads(p.read_text(encoding="utf-8"))
    if len(lines) != 1:
        print(f"SKILL.md has {len(lines)} lines of instruction. It should have one: what you want.")
        return 1
    print(f"OK: one line. ({lines[0]!r})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
