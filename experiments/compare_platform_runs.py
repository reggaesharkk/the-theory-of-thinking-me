"""Cross-check the Windows and WSL2 scientific result files."""

from __future__ import annotations

import json
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    win = json.loads((ROOT / "evidence" / "results.json").read_text(encoding="utf-8"))
    wsl = json.loads((ROOT / "evidence" / "wsl2" / "results.json").read_text(encoding="utf-8"))
    win_euler = win["historical_euler_t40"]
    wsl_euler = wsl["historical_euler_t40"]
    state_hex_equal = win_euler["state_hex"] == wsl_euler["state_hex"]
    grid_equal = win["historical_grid"] == wsl["historical_grid"]
    exact_threshold_equal = win["endogenous"]["threshold"] == wsl["endogenous"]["threshold"]

    def flatten_numbers(value):
        if isinstance(value, dict):
            for item in value.values():
                yield from flatten_numbers(item)
        elif isinstance(value, list):
            for item in value:
                yield from flatten_numbers(item)
        elif isinstance(value, (int, float)) and not isinstance(value, bool):
            yield float(value)

    branch_a = list(flatten_numbers(win["endogenous"]["k1_5_branches"]))
    branch_b = list(flatten_numbers(wsl["endogenous"]["k1_5_branches"]))
    branch_max_abs_diff = max((abs(a - b) for a, b in zip(branch_a, branch_b)), default=0.0)
    branch_shapes_equal = len(branch_a) == len(branch_b)
    def inspect_svgs(folder: Path):
        checks = []
        for path in sorted(folder.glob("*.svg")):
            root = ET.parse(path).getroot()
            checks.append({"file": path.name, "valid_xml": True,
                           "has_viewbox": root.attrib.get("viewBox") == "0 0 920 520"})
        return checks

    svg_checks = inspect_svgs(ROOT / "evidence" / "plots")
    wsl_svg_checks = inspect_svgs(ROOT / "evidence" / "wsl2" / "plots")

    checks = {
        "historical_euler_state_hex_equal_windows_wsl2": state_hex_equal,
        "historical_grid_equal": grid_equal,
        "exact_threshold_certificate_equal": exact_threshold_equal,
        "branch_numeric_shape_equal": branch_shapes_equal,
        "branch_numeric_max_abs_difference": branch_max_abs_diff,
        "branch_numeric_within_1e_12": branch_shapes_equal and branch_max_abs_diff <= 1e-12,
        "all_eight_svg_files_parse": len(svg_checks) == 4 and len(wsl_svg_checks) == 4 and all(
            x["valid_xml"] for x in svg_checks + wsl_svg_checks
        ),
        "all_eight_svg_viewboxes_valid": len(svg_checks) == 4 and len(wsl_svg_checks) == 4 and all(
            x["has_viewbox"] for x in svg_checks + wsl_svg_checks
        ),
        "windows_environment": win["environment"],
        "wsl2_environment": wsl["environment"],
        "svg_checks": svg_checks,
        "wsl2_svg_checks": wsl_svg_checks,
    }
    if not all(checks[name] for name in (
        "historical_euler_state_hex_equal_windows_wsl2", "historical_grid_equal",
        "exact_threshold_certificate_equal", "branch_numeric_within_1e_12",
        "all_eight_svg_files_parse", "all_eight_svg_viewboxes_valid",
    )):
        raise SystemExit("cross-platform comparison failed")
    (ROOT / "evidence" / "platform_comparison.json").write_text(
        json.dumps(checks, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(checks, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
