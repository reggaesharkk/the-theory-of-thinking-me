# Reproducing the results

From the repository root, with Python 3.10+:

```sh
python experiments/replay_historical.py
python -O experiments/replay_historical.py
python -OO experiments/replay_historical.py
python experiments/exact_checks.py
python experiments/threshold_analysis.py
python experiments/run_research.py
python experiments/check_reconstruction_counterexample.py
python experiments/compare_platform_runs.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
python -OO -m unittest discover -s tests -v
```

The exact checks, threshold analysis, full harness, and cross-platform comparison use NumPy and SymPy. On WSL2, a temporary virtual environment with system NumPy plus SymPy 1.14.0 was used; no system Python packages were changed. To keep Linux artifacts separate from Windows results:

```sh
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install sympy==1.14.0
THEORY_OF_ME_EVIDENCE_DIR="$PWD/evidence/wsl2" .venv/bin/python experiments/run_research.py
```

The WSL2 results in `evidence/wsl2/` were generated with Python 3.14.4, NumPy 2.3.5, and SymPy 1.14.0. The Windows results use Python 3.12.10, NumPy 2.5.3, and SymPy 1.14.0. `compare_platform_runs.py` checks historical Euler hex equality, exact grid and threshold equality, branch numerical tolerance, and SVG parsing.

The historical PowerShell source and transcripts are preserved only in the local `original/` directory and are excluded from public commits. Their source hashes and local replay receipt are in `docs/ORIGINAL_SOURCE_PROVENANCE.md` and `receipts/`.

## Lean and Mathlib

With Lean `4.35.0` selected by `lean-toolchain`, from the `lean/` directory:

```sh
lake exe cache get Mathlib.Basic.Real.Basic Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.NormNum Mathlib.Tactic.Ring
lake build
lake build TheoryOfMeMathlib
```

The pinned Mathlib cache fetch used 893 files in the recorded WSL2 run. The default core target and the optional Mathlib target both built; declaration-level axiom dependencies are listed in `docs/FORMAL_PROOF_LEDGER.md`.
