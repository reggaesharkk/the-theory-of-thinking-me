"""Reject Lean placeholders and custom axiom declarations in project sources."""
from __future__ import annotations

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
LEAN_FILES = sorted((ROOT / "lean").glob("*.lean"))
if not LEAN_FILES:
    raise SystemExit("no Lean source files found")

for path in LEAN_FILES:
    source = path.read_text(encoding="utf-8")
    without_comments = re.sub(r"/-.*?-/", "", source, flags=re.S)
    without_comments = re.sub(r"--[^\n]*", "", without_comments)
    forbidden = (
        (r"(?m)^\s*axiom\s+[A-Za-z_]", "custom axiom"),
        (r"\b(?:sorry|admit|sorryAx)\b", "placeholder"),
        (r"\bnative_decide\b", "non-kernel computation"),
    )
    for pattern, label in forbidden:
        if re.search(pattern, without_comments):
            raise SystemExit(f"{label} found in {path.relative_to(ROOT)}")
print(f"checked {len(LEAN_FILES)} Lean files: no placeholder or custom axiom declarations")

