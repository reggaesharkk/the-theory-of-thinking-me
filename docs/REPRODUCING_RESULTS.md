# Reproducing the results

## Python research gates

Use Python 3.12. On Windows ARM64, WSL2 ARM64, or Linux x86-64, install `requirements-ci.txt` in an isolated environment. From the repository root:

```sh
python scripts/check_test_inventory.py
python scripts/check_lean_source.py
python -m unittest -v test_model
python -m unittest discover -s tests -v
python -O -m unittest -v test_model
python -O -m unittest discover -s tests -v
python -OO -m unittest -v test_model
python -OO -m unittest discover -s tests -v
python experiments/replay_historical.py
python -O experiments/replay_historical.py
python -OO experiments/replay_historical.py
python experiments/exact_checks.py
python experiments/threshold_analysis.py
python experiments/check_reconstruction_counterexample.py
python experiments/finite_family_bounds.py
python experiments/self_model_development.py
python experiments/run_research.py
python scripts/manage_manifests.py --check
```

The inventory check requires at least 5 foundation, 15 Phase II, and 15 Phase II-B test methods and rejects test code that uses Python's removable `assert` statement. The recorded Phase II-B matrix has 5 foundation and 40 research tests in each Python optimization mode; the research set contains 15 Phase II and 25 Phase II-B cases.

## Separate output directories

Set `THEORY_OF_ME_EVIDENCE_DIR` to keep the full harness output separate from the checked-in historical results. The four Phase II-B scripts accept `THEORY_OF_ME_PHASE2B_OUTPUT_DIR`:

```sh
THEORY_OF_ME_EVIDENCE_DIR="$PWD/work/full-run" python experiments/run_research.py
THEORY_OF_ME_PHASE2B_OUTPUT_DIR="$PWD/work/phase2b" python experiments/threshold_analysis.py
THEORY_OF_ME_PHASE2B_OUTPUT_DIR="$PWD/work/phase2b" python experiments/check_reconstruction_counterexample.py
THEORY_OF_ME_PHASE2B_OUTPUT_DIR="$PWD/work/phase2b" python experiments/finite_family_bounds.py
THEORY_OF_ME_PHASE2B_OUTPUT_DIR="$PWD/work/phase2b" python experiments/self_model_development.py
```

The exact threshold and finite-family computations use Python's rational arithmetic and pinned SymPy/NumPy dependencies; the finite witness and class statistics are exact for the declared labeled Moore-machine family. Floating-point eigenvalue lists are diagnostics, not the stability proof. The CI workflow also runs on Ubuntu x86-64 and stores generated outputs under the runner's temporary directory.

## WSL2 ARM64

To keep builds and temporary dependencies on D:, create a venv outside the public repository. The previously recorded WSL2 environment used Python 3.14.4, NumPy 2.3.5, and SymPy 1.14.0:

```sh
python3 -m venv --system-site-packages /mnt/d/Codex/theory-of-me-phase2/venv
/mnt/d/Codex/theory-of-me-phase2/venv/bin/python -m pip install sympy==1.14.0
cd /mnt/d/Codex/theory-of-me-phase2/repo
THEORY_OF_ME_EVIDENCE_DIR="$PWD/work/wsl2-full" /mnt/d/Codex/theory-of-me-phase2/venv/bin/python experiments/run_research.py
```

The original Phase II platform comparison is preserved separately. It checks historical Euler bit patterns, exact grid and threshold equality, branch-coordinate tolerances, and SVG parsing. The Phase II-B branch-stability claim uses the analytic Schur/Perron argument in `BIFURCATION_AND_STABILITY_AUDIT.md`.

## Lean and Mathlib

The toolchain and Mathlib revision are pinned in `lean/`. On WSL2 ARM64 or the x86-64 CI runner, from `lean/` run:

```sh
lake build TheoryOfMe
lake build TheoryOfMeMathlib
lake env lean TheoryOfMe.lean
lake env lean TheoryOfMeMathlib.lean
```

The recorded Mathlib cache was fetched into D:. The declaration-level `#print axioms` output is preserved in `receipts/phase2b_lean_build_2026-11-30.txt`; the exact theorem assumptions and axiom dependencies are in `FORMAL_PROOF_LEDGER.md`. These Lean checks cover algebraic statements and boundary inequalities, not continuous-time ODE existence, invariance, convergence, or bifurcation theorems.

## Historical sources and provenance

`evidence/source_hashes.json` records the SHA-256 digest and original byte length of each of the five supplied sources without publishing their local paths. The exact original bytes remain in the private archive. Public historical excerpts are sanitized transcriptions; they are not asserted to be byte-identical copies. The supplied historical Python transcript's PASS text still appears under optimization because its original guards use `assert`; the corrected `unittest` suites above remain active under `-O` and `-OO`.

`receipts/` distinguishes integrity, replay, formal checking, and claim status. Hashes are unsigned integrity values, not authenticated provenance. See `docs/PHASE_II_B_FINAL_AUDIT.md` for the test receipts, all evidence classes, and open gates.
