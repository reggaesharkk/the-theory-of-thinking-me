# Execution receipt index

Receipts are dated for the recorded run and omit account/device names and absolute local paths where possible. They distinguish source-byte integrity, replay success, formal checking, mathematical evidence, and authorization.

## Historical Phase II record

- `source_hash_verification_2026-11-29.txt`: original source and preserved-copy SHA-256 checks.
- `powershell_5_1_replay_2026-11-29.txt`: historical PowerShell 5.1 rerun. The original attachment was not changed; a derived UTF-8-BOM copy was needed for PowerShell 5.1 parsing.
- `ubuntu_original_*`: executable Python replay extracted from the supplied Ubuntu transcript. Its `assert` gates disappear under `-O` and `-OO`, even though PASS text remains.
- `historical_*`: audited sanitized transcription replay on Windows Python 3.12.10 under normal, `-O`, and `-OO`.
- `tests_*`, `wsl2_tests_*`, and `wsl2_tests_venv_*`: earlier 15-case Phase II test receipts.
- `exact_checks_*`, `threshold_analysis_*`, `run_research_*`, and their `wsl2_` counterparts: earlier exact arithmetic, threshold, and numerical harness replays.
- `platform_comparison_2026-11-29.txt`: historical Euler bit patterns, exact-certificate comparison, branch tolerances, and SVG parsing.
- `operator_counterexample_2026-11-29.txt`: historical finite-state distance expansion.
- `lean_core_check_*`, `lean_lake_build_*`, `lean_mathlib_attempt_*`, and `lean_mathlib_success_*`: baseline Lean development, including the pre-cache failure and later successful pinned Mathlib build.

## Phase II-B record — 30 November 2026

- `source_hash_verification_2026-11-30.txt`: independent PowerShell/Python hashes and byte equality for all five private originals.
- `phase2b_windows_test_matrix_2026-11-30.json` and `phase2b_wsl2_test_matrix_2026-11-30.json`: six passing runs per ARM64 environment (foundation 5 and research 40 in normal, `-O`, and `-OO` modes), plus inventory and Lean-source checks. Their `.txt` companions preserve each command's unittest output.
- `phase2b_test_inventory_2026-11-30.json`: combined static/dynamic inventory and platform matrix summary.
- `phase2b_exact_checks_2026-11-30.txt`: exact nominal equilibrium identity and nine rational-grid cases.
- `phase2b_full_run_2026-11-30.txt`: independent full numerical harness run into a fresh Phase II-B evidence directory.
- `evidence/phase2b/threshold_analysis.json`: exact rational/Sturm threshold and fold interval certificate, plus floating-point diagnostic spectra.
- `evidence/phase2b/operator_counterexample_v2.json`: preserved v1 replay and exact rooted-v2 counterexample; search scope and computation counts are explicit.
- `evidence/phase2b/finite_family_bounds.json`: exact observation-class, class-diameter, and minimax-radius results for four reset-query budgets.
- `evidence/phase2b/self_model_development.json`: single-target development-feasibility observer run; not confirmatory and not computation-matched.
- `evidence/phase2b/research_execution_receipt.json`: unsigned content-linked observer receipt. It does not authenticate provenance or hide the public target.
- `phase2b_lean_failed_attempt_2026-11-30.txt`: non-verbatim summary of the superseded failed proof attempt; it states that no complete failure transcript was preserved.
- `phase2b_lean_build_2026-11-30.txt`: successful clean build of both pinned targets and declaration-level axiom output. The Mathlib build completed with one harmless unused-simp-argument linter warning; no proof or placeholder errors occurred.

The Mathlib build output covers 18 declarations; together with three core declarations, the formal ledger lists 21. The real-number theorems report Lean's standard `propext`, `Classical.choice`, and `Quot.sound` dependencies. The two generic reconstruction identities report no axioms. No receipt is a signature, authorization attestation, or substitute for the analytic proof record.