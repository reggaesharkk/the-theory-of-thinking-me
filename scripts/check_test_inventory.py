"""Fail if the original or Phase II-B optimized-safe unittest suites shrink."""
from __future__ import annotations

import ast
import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
SOURCES = {
    "foundation": ROOT / "test_model.py",
    "phase_ii": ROOT / "tests" / "test_research.py",
    "phase_ii_b": ROOT / "tests" / "test_phase2b.py",
}


def count_tests(path: Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    if any(isinstance(node, ast.Assert) for node in ast.walk(tree)):
        raise SystemExit(f"built-in assert is not optimization-safe in {path}")
    return sum(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test_")
        for node in ast.walk(tree)
    )


counts = {}
for suite, path in SOURCES.items():
    if not path.is_file():
        raise SystemExit(f"missing required suite: {path}")
    counts[suite] = count_tests(path)
if counts["foundation"] < 5:
    raise SystemExit(f"foundation suite has only {counts['foundation']} tests; expected at least 5")
if counts["phase_ii"] < 15:
    raise SystemExit(f"Phase II suite has only {counts['phase_ii']} tests; expected at least 15")
if counts["phase_ii_b"] < 15:
    raise SystemExit(f"Phase II-B suite has only {counts['phase_ii_b']} tests; expected at least 15")

spec = importlib.util.spec_from_file_location("phase2_foundation_tests", SOURCES["foundation"])
if spec is None or spec.loader is None:
    raise SystemExit("could not load the foundation test module")
foundation_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(foundation_module)
discovered_foundation = unittest.defaultTestLoader.loadTestsFromModule(foundation_module).countTestCases()
discovered_research = unittest.defaultTestLoader.discover(str(ROOT / "tests"), pattern="test*.py").countTestCases()
expected_research = counts["phase_ii"] + counts["phase_ii_b"]
if discovered_foundation != counts["foundation"]:
    raise SystemExit(
        f"foundation discovery found {discovered_foundation}; static inventory found {counts['foundation']}"
    )
if discovered_research != expected_research:
    raise SystemExit(
        f"research discovery found {discovered_research}; expected {expected_research} from the required suites"
    )
print("test inventory and discovery:", {
    **counts,
    "discovered_foundation": discovered_foundation,
    "discovered_research": discovered_research,
})

