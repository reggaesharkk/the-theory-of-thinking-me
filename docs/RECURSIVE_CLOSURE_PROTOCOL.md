# Recursive reconstruction protocol v0.1

**Status: FROZEN PROSPECTIVE SPECIFICATION; confirmatory study not run.** World A, its operator, and its counterexample are development material and are excluded from confirmatory scoring. This protocol's SHA-256 is recorded in `evidence/protocol_sha256.txt`. Any change requires a new protocol version and a new study label.

## Population, splits, and hypotheses

The target family is all canonical three-state, two-action, binary-output Mealy machines (`3^6×2^3=5832`). The reset state is 0. World A is excluded. The development cohort is 40 machines sampled without replacement from the reachable, behaviorally minimal subset, using seed `0x44455631`. The confirmatory cohort contains 80 machines sampled without replacement from the same subset using seed `0x54484D45`, rejecting development indices. The negative-control cohort contains 20 pairs sampled from machines where state 2 is unreachable, using seed `0x4E4F4E49`; in the paired variant, flip state 2's output and replace each of its two targets `j` by `(j+1) mod 3`. This preserves reset-state observations while changing the hidden rule table. Candidate selection uses 32-bit LCG `x←(1664525x+1013904223) mod 2^32`, rejecting values at or above `floor(2^32/5832)×5832` before reducing modulo 5832 and rejecting duplicate indices. Eligibility and accepted indices are committed before scoring.

Primary question: on the 80 identifiable confirmatory machines, at equal oracle data and computation budgets, does a self-policy-modeling observer reduce held-out behavior error relative to a matched non-self-modeling active system-identification observer? The null is no positive paired improvement. A one-sided paired permutation test on machine-level errors uses `α=.05`; the primary effect is mean baseline error minus mean self-model arm error, with a 95% paired bootstrap interval also reported. Only a positive effect whose interval excludes zero is counted as evidence for this finite benchmark. The 20 nonidentifiable pairs are analyzed separately as negative controls.

## Acquisition, interventions, and budgets

Each arm receives at most 64 action transitions per world, at most 16 separately budgeted observer-policy probes, and at most 5832 candidate-table evaluations per world. Acquisition strings may be adaptively chosen only from lengths 1–6; the 64-transition cap counts every action applied, not each reset. All arms use the same fixed compute accounting; no model receives extra hidden-world output symbols. The oracle is an upper-bound control and is excluded from the inferential comparison. The exact acquisition policy is frozen with the code before the confirmatory split is generated.

The primary held-out endpoint averages per-symbol output mismatch over all 384 action strings of lengths 7–8 from reset state 0, with clean observations. Acquisition is restricted to lengths 1–6, so these sequences remain unseen. Secondary intervention scoring repeats the held-out set from each selectable start state 0, 1, and 2. Additional predeclared conditions use independent 10% and 25% output-flip noise, a fixed 20% output-mask rate, and a shift from uniform start-state weighting to `(0.8,0.1,0.1)`. For machine index `i` and condition ID `q` (`1`=10% flips, `2`=25% flips, `3`=mask), initialize the observation LCG at `(0x4E4F4953+1009i+9176q) mod 2^32`; evaluation noise uses a separate seed offset of `2^31`. Where the acquisition channel cannot identify an unreachable rule, score distance to the observation-equivalence class and report full-table distance separately; do not count the hidden table as identified. Direct start-state override is a distinct intervention condition and must be reported separately from reset-only observations.

## Arms

1. Uniform random consistent candidate after each acquisition batch.
2. Ordinary active system identification using candidate disagreement, without a self-process model.
3. Matched non-self-modeling predictor with the same predictor capacity, data, and compute budget.
4. Computationally matched exhaustive candidate search with the same search cap.
5. Self-modeling observer that predicts its own policy/probe outcomes, then uses that model to select world queries; its self score is evaluated on held-out policy probes and is not defined from reconstruction success.
6. Oracle with hidden transition table; upper bound only.

## Recursive endpoint and falsification

For each proposed successor `Uₙ₊₁=C_B(Uₙ)`, report fidelity `1−Dtable(U₀,Uₙ)`, consecutive error `Dtable(Uₙ,Uₙ₊₁)`, held-out behavior error, and candidate entropy. Iterate eight generations with the same frozen budget and selection rule. Recursive consistency without fidelity to `U₀` is a failure, not closure. The development operator already has a fixed-distance expansion counterexample; no contraction assumption is made.

Before confirmatory execution, freeze and hash the observer code, candidate order, split indices, seeds, metrics, and analysis. A leaked split, unequal budget, failed replay, or absent control invalidates the affected comparison. If self-modeling adds no measurable benefit, report the null or adverse result without changing endpoints. Extensions receive a new protocol version.

## Current implementation gate

The finite environment, fixed operator, distances, and one-target development replay exist. The self-modeling observer, eligibility/sampling generator, control arms, budget accounting, held-out analysis, and paired statistical test are not implemented. This is a frozen specification, not an executable preregistration or confirmatory result.
