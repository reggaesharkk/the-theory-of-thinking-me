# Execution receipt index

Receipt dates are the current verification date, 2026-11-29. Each run records its process exit code. Receipts contain result text and environment details, with machine/account names and local paths omitted.

- `source_hash_verification_2026-11-29.txt`: source and preserved-copy SHA-256 checks using PowerShell and Python.
- `powershell_5_1_replay_2026-11-29.txt`: successful PowerShell 5.1 rerun. The first no-BOM UTF-8 temporary-script invocation was parsed as ANSI and failed; a derived UTF-8-BOM copy ran successfully. The original attachment was not changed.
- `ubuntu_original_*`: exact executable Python heredoc extracted from the supplied Ubuntu terminal record and replayed on WSL2 Python 3.14.4. Under `-O` and `-OO`, `assert` statements are disabled while PASS text still prints.
- `historical_*`: separate audited transcription replay on Windows Python 3.12.10 under normal, `-O`, and `-OO` modes.
- `tests_*` and `wsl2_tests_*`: 15 corrected `unittest` cases under the recorded interpreter/mode combinations.
- `exact_checks_*`, `threshold_analysis_*`, and `run_research_*`: Windows exact arithmetic and full numerical harness.
- `wsl2_exact_checks_*`, `wsl2_threshold_analysis_*`, and `wsl2_run_research_*`: same analyses under WSL2 ARM64 in an isolated virtual environment.
- `platform_comparison_*`: exact cross-platform Euler bits, algebraic certificate equality, numerical branch tolerance, and SVG XML checks.
- `operator_counterexample_*`: exact finite-state distance-expansion witness.
- `lean_core_check_*`: kernel output and `#print axioms` for the Lean core declarations.
- `lean_lake_build_2026-11-29.txt`: successful native WSL2 ARM64 build of the default core target.
- `lean_mathlib_attempt_2026-11-29.txt`: the optional real-valued Mathlib source failed to elaborate because imported `.olean` modules were not cached; its declarations are not counted as formal results.

The initial WSL system Python had NumPy but no SymPy. SymPy 1.14.0 was installed only in a temporary workspace virtual environment; the full WSL analyses then exited successfully. The pinned Mathlib source checkout is present, but its imported compiled modules were unavailable and the separate Mathlib proof file remains unverified.
