# Reconstruction operator and distance

For the fixed finite hypothesis family, `C_B(U)` queries target `U` using a declared finite set `B` of reset action strings, filters every candidate that reproduces those observations, and returns the lexicographically first consistent candidate. The present implementation searches all 5832 candidates, so its query-information budget is varied while its exhaustive compute budget is fixed. The reported experiment records candidate count and candidate evaluations.

The predeclared table distance is

`Dtable(U,V) = min_π Hπ(U,V) / (3n+1)`

for equal-size `n`-state machines, where `Hπ` counts output-table mismatches, the `2n` transition-target mismatches after state relabeling `π`, and a reset-state mismatch. Here `n=3`, so the denominator is 10. The minimum ranges only over permutations that respect the designated reset state. Thus `0≤Dtable≤1`; it measures full rule-table disagreement modulo state names.

This distance is not a predictive loss. An additional held-out behavior distance compares output sequences on a separately declared sequence set. Neither finite held-out scores nor agreement on reset sequences establishes causal equivalence for hidden unreachable states. For observationally nonidentifiable targets, a future confirmatory endpoint should use distance to the consistent equivalence class and report full table error separately.

## Preserved non-contraction counterexample — COUNTEREXAMPLE

For `B=((),(0,),(1,))`, an exhaustive lexicographic query search gives:

- `Dtable(U,V)=2/10=0.2`;
- `Dtable(C_B(U),C_B(V))=3/10=0.3`.

The exact machines and verifier are in `experiments/check_reconstruction_counterexample.py` and `evidence/operator_counterexample.json`. Consequently this particular `C_B` is not nonexpansive (`L≤1`) under this fixed distance; no contraction theorem with `L<1` can be asserted for the unrestricted family. This counterexample says nothing universal about other operators, budgets, or distances. The distance was fixed before searching for it.
