#!/usr/bin/env python3
"""Validate the repository's Agent-facing knowledge map and required files."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md", "ARCHITECTURE.md", "docs/README.md", "docs/PLANS.md",
    "docs/QUALITY_SCORE.md", "docs/SECURITY.md", "docs/RELIABILITY.md",
    "docs/design-docs/index.md", "docs/design-docs/core-beliefs.md",
    "docs/product-specs/index.md", "docs/exec-plans/active/README.md",
    "docs/exec-plans/tech-debt-tracker.md",
]

def main() -> int:
    errors = []
    for item in REQUIRED:
        if not (ROOT / item).is_file():
            errors.append(f"missing required file: {item}")
    agents = ROOT / "AGENTS.md"
    if agents.exists():
        count = len(agents.read_text(encoding="utf-8").splitlines())
        if count > 100:
            errors.append(f"AGENTS.md is {count} lines; keep the entry map <= 100 lines")
    index = ROOT / "docs/README.md"
    if index.exists():
        content = index.read_text(encoding="utf-8")
        for target in ("design-docs/core-beliefs.md", "PLANS.md",
                       "QUALITY_SCORE.md", "SECURITY.md", "RELIABILITY.md"):
            if target not in content:
                errors.append(f"docs/README.md does not link to {target}")
    if errors:
        print("Repository harness validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    print(f"Repository harness validation passed ({len(REQUIRED)} required files checked).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
