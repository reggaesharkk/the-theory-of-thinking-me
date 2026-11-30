# Reconstruction operator and rooted table distance

For a declared reset-query set \(B\), let \(O_B(U)\) be the complete output transcript
from world \(U\), including the initial state output on every reset. A deterministic
selector \(s\) chooses one hypothesis consistent with the transcript, and
\[
C_B(U)=s(O_B(U)).
\]
The development implementation uses the lexicographically first consistent candidate in
the complete 5,832 labeled-table family. The selector is deterministic and consistent on
its declared family.

## Versioned distances

For equal-size \(n\)-state Moore machines, let \(H_\pi(U,V)\) count state-output and
transition-target mismatches after relabeling by \(\pi\).

- **V1, historical:** \(D_1(U,V)=\min_\pi(H_\pi+\mathbf 1[\pi(r_U)\ne r_V])/(3n+1)\),
  where all permutations are allowed and \(r_U,r_V\) are reset states. The Phase II
  witness remains \(2/10\to3/10\).
- **V2, rooted:** \(D_2(U,V)=\min_{\pi(r_U)=r_V}H_\pi/(3n)\). The reset state is fixed by
  the observation convention, so it is not another table entry. This is a metric on
  rooted-isomorphism classes and a pseudometric on labeled tables.

The old V1 witness does not transfer to V2: it gives \(4/9\to3/9\). An exact finite search
enumerates all 5,832 candidate tables and groups them by transcripts for the same budget
\(B=((),(0),(1))\), then checks ordered class and candidate pairs until it finds a V2
witness \(1/9\to2/9\). It stops at the first verified witness and does not rank all
possible witnesses. Thus this fixed selector is not
nonexpansive for either version, but the two numerical witnesses are distinct. Exact
machines, transcripts, counter counts, and search code are in
experiments/check_reconstruction_counterexample.py and
evidence/phase2b/operator_counterexample_v2.json.

## Finite reconstruction obstruction

If \(O_B(U)=O_B(V)\), then determinism gives the same reconstruction \(W=s(O_B(U))\) for
both targets. For any pseudometric \(D\), the triangle inequality yields
\[
D(U,V)\le D(U,W)+D(V,W),
\quad
\max(D(U,W),D(V,W))\ge D(U,V)/2.
\]
This is a worst-case lower bound for every deterministic consistent selector. For a
randomized estimator whose outputs lie in a metric or pseudometric space containing
U and V. Couple the two indistinguishable targets with the same random tape, whose
distribution is independent of the hidden target. They induce the same estimate for each
tape value. Taking expectations in the triangle inequality gives
\[
\max\{\mathbb E D(U,\widehat U),\mathbb E D(V,\widehat U)\}\ge D(U,V)/2.
\]

For a finite observation-equivalence class \(E_y=\{U:O_B(U)=y\}\), its exact minimax
radius is
\[
\rho(E_y)=\min_{W\in E_y}\max_{U\in E_y}D_2(U,W).
\]
The globally worst-case finite error is \(\max_y\rho(E_y)\). Exact selector error, class
diameter, minimax radius, and transcript counts for four budgets are in
evidence/phase2b/finite_family_bounds.json.

## Closure is not fidelity

If the selector is consistent, \(O_B(s(y))=y\) for each attainable transcript \(y\).
Therefore
\[
C_B(C_B(U))=s(O_B(s(O_B(U))))=s(O_B(U))=C_B(U).
\]
The fixed points are exactly the selector outputs: `Fix(C_B)={s(y): y is attainable}`.
Within each observation-equivalence class `E_y={U:O_B(U)=y}`, every target maps to
`s(y)`, and consistency puts `s(y)` in that class. Thus there is exactly one fixed
selector output per attainable transcript, so the fixed-point count equals the number of
observation signatures. Idempotence establishes closure under this operator. It does not establish
\(C_B(U)=U\), small \(D_2(U,C_B(U))\), or recovery of unobserved rules.

Exact recovery modulo rooted isomorphism is possible for a target only when its entire
observation class has rooted distance zero. A finite class with positive radius imposes an
irreducible reconstruction error even with unlimited compute after the same observations.

## Cost accounting and claim boundary

The fixed three-query counterexample uses three resets, two action transitions, and five
observed world output symbols per target; the reset output is counted each time. Filtering
one target scans 5,832 candidate tables and may simulate up to 29,160 candidate output
symbols for these five observations. The exhaustive witness search additionally evaluates
all candidate transcripts and rooted relabelings; its compute counters are recorded in the
machine-readable result. No initial output, transition, probe, or candidate evaluation is
treated as free.

These results apply to this finite Moore family, selector, query budget, and rooted table
metric. They do not imply a contraction or noncontraction theorem for other operators,
worlds, or distances.
