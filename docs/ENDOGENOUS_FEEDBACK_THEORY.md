# Endogenous technology feedback: candidate extension

The new equation is `T' = αRΨ(1−T/Tmax)−βT+u(t)`, with positive `α,β,Tmax` and the Phase I equations using instantaneous `T`. It is a candidate model, not part of the manuscript's established results. The coefficients are illustrative, not measured constants.

## Invariance and extinction — PROVED_ANALYTIC

For continuous `u(t)≥0`, the box `0≤R,Ψ≤1`, `Γ≥0`, `0≤T≤Tmax` is invariant provided `u(t)≤βTmax`. At `T=0`, `T'=αRΨ+u≥0`; at `T=Tmax`, `T'=−βTmax+u≤0`. The ceiling bound is also necessary for universal invariance at the upper face: if `u>βTmax` there, the vector field points outside. A bounded invariant box gives global existence. A useful information bound uses `T̄=Tmax` in the Phase I inequality.

The extinction equilibrium is `(0,0,0,0)`. Its Jacobian is lower triangular with eigenvalues `−b,−d,−g,−β`, so it is locally exponentially stable for every positive parameter choice. If the fixed-parameter model has no positive equilibrium, order comparison from the lower zero solution and upper box corner shows global attraction to extinction. Above the positive-equilibrium threshold, extinction remains locally stable, so its basin coexists with at least one nonzero invariant state; basin boundaries have not been certified.

## Positive equilibria and exact threshold — EXACT_ARITHMETIC_VERIFIED

At a positive equilibrium, the first three equations equal `E(T)` from Phase I. With `k=α/β`,

`k(T)=T/[R*(T)Ψ*(T)(1−T/Tmax)]`, for `0<T<Tmax`.

For the supplied coefficients and `Tmax=1`, exact rational elimination produces a degree-seven stationary polynomial in `T` and a degree-seven threshold polynomial in `k`. Sturm root counts, exact endpoint signs, square-freeness, and exact algebraic branch enclosures in `experiments/threshold_analysis.py` isolate a unique interior minimum:

- `Tcrit ∈ [0.2290853819477, 0.2290853819478]`;
- `kcrit ∈ [1.34048154236, 1.34048154237]`;
- for `β=0.35`, `αcrit ∈ [0.469168539826, 0.4691685398295]`.

Both endpoint limits of `k(T)` diverge, so an interior minimum exists. The exact stationary-root count on `(0,1)` is one; the physical-branch derivative signs at the isolating interval endpoints are negative then positive, associating that root with the unique minimum. Thus there are no positive equilibria below threshold, one fold equilibrium at threshold, and two positive equilibria above threshold for this coefficient set. The always-present extinction equilibrium is counted separately.

The branch stability signs and the nondegenerate fold are closed in
`BIFURCATION_AND_STABILITY_AUDIT.md`: the 3D block is Hurwitz at every positive
equilibrium, and the full 4D spectral abscissa has the sign of (-k'(T)). Hence the lower
branch has a positive dominant real eigenvalue and the upper branch is Hurwitz. The fold
has a simple zero eigenvalue, negative remaining real parts, nonzero parameter
transversality, and nonzero quadratic coefficient, certified for the nominal rational
coefficients by exact interval arithmetic.

These results do not locate global basin boundaries, prove global persistence above
threshold, classify every periodic orbit, establish hysteresis under dynamic sweeps, or
give a universal threshold formula for every coefficient set.
