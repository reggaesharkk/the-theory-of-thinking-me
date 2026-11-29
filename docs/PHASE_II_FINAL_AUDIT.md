# Phase II final audit

## Completed evidence

- **Originals:** five attachments preserved byte-for-byte locally. SHA-256 digests were independently computed on source and copy by Windows PowerShell and Python; see the provenance ledger and receipt. Raw attachments and account/device names are not committed.
- **Historical replay:** all nine grid outputs reproduce at six decimals. Windows PowerShell 5.1 replay exits 0. The supplied Python replay also exits 0 under WSL2 Python 3.14.4 ARM64. Its PASS labels continue under `-O`/`-OO` after its assertions have been stripped; the corrected 15-test suite passes in normal, `-O`, and `-OO` modes on both Windows ARM64 Python 3.12.10 and WSL2 ARM64 Python 3.14.4.
- **Analytic foundation:** invariant domain, information envelope, global continuation, unique physical equilibrium, global attraction, local exponential stability, strict parameter monotonicity, strong/weak limits, and bounded-input comparisons are stated with proof details. The strict weighted contraction condition is sufficient and fails at nominal parameters.
- **Exact arithmetic:** the elimination identity, nine exact nominal-grid cases, and the fixed-coefficient endogenous threshold are recomputed. The threshold is isolated in exact rational intervals; the branch spectra remain numerical.
- **Computational work:** independent explicit Euler and RK4 implementations, 50/80-digit Decimal sensitivity replay, timestep refinement, forcing scenarios, seeded perturbations, Jacobian finite-difference check, candidate equilibrium branches, and one finite Mealy-world reconstruction study are present. Four SVG plots per platform are generated from those runs. The current Windows/WSL Euler hex values match exactly; the exact threshold certificate matches; sampled numerical branches agree within `5.6e-16`.
- **Recursive operator:** a concrete finite operator and predeclared rule-table/behavior distances are implemented. An exact counterexample shows this operator expands a pair's distance from `2/10` to `3/10` for a fixed three-query budget.
- **Protocol:** a prospective protocol is frozen and hashed. No confirmatory comparison has been run.
- **Formalization:** the pinned Lean 4.35.0 default target built successfully with native WSL2 ARM64 Lean. Core checks include two exact polynomial endpoint signs and one distributivity identity. A separate Mathlib source file contains real-valued endpoint signs, an equilibrium-elimination identity, and a generic positive-root uniqueness lemma, but its target did not compile because the imported Mathlib `.olean` cache was unavailable. These declarations are not counted as verified. No ODE theorem is Lean-checked.

## Failed or unavailable gates

- WSL2 system Python has NumPy but no SymPy. The full exact and numerical run was completed in a temporary virtual environment with system NumPy and SymPy 1.14.0; system Python was not changed.
- The default native `lake build` target completed successfully and its three declaration-level `#print axioms` results were captured. The optional Mathlib target failed to elaborate because no imported Mathlib `.olean` files were cached; a targeted cache request remained silent and was stopped. The real-valued Mathlib declarations remain unverified.
- No stable self-modeling observer or matched baseline arms exist yet. World A uses one development target and exhaustive candidate search; it does not test a self-modeling benefit.
- The protocol does not yet have a locked executable observer, generated split, or analysis code. It is frozen specification only.
- Full-system saddle-node nondegeneracy, certified branch spectra, basin boundaries, hysteresis, global persistence above threshold, and broad parameter dependence remain open.

## Status by evidence class

`PROVED_ANALYTIC`: continuous-time invariance, boundedness, equilibrium uniqueness, convergence, sensitivity signs, and comparison statements under listed hypotheses.

`EXACT_ARITHMETIC_VERIFIED`: rational equilibrium elimination/checks; one-coefficient-set threshold polynomial and exact root intervals; finite-machine distances for the retained counterexample.

`LEAN_KERNEL_CHECKED`: three default-target core declarations; no ODE-level formal theorem. The separate Mathlib source has not passed the kernel.

`NUMERICALLY_REPRODUCED`: historical rounded Euler values, PowerShell 5.1 script, corrected test suite across six mode/platform combinations, and Windows/WSL2 numerical experiments.

`EXPLORATORY`: branch eigenvalues, finite-time basin ray, periodic response, finite-world one-target reconstruction curve, and recursive iterations.

`CONDITIONAL`: finite-time Grönwall and weighted contraction/ISS bounds under their stated hypotheses.

`COUNTEREXAMPLE`: the fixed finite operator is not nonexpansive under the fixed table distance.

`OPEN`: compiling the optional Mathlib declarations; true self-modeling agent and budget-matched controls; confirmatory study; broader novelty review; physical interpretation.

The exact branch, commit, PR state, and final file manifest are supplied in the handoff message. No merge was performed.
