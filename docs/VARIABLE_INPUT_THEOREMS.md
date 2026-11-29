# Bounded time-varying technology input

Let `T(t)` be continuous with `0≤T(t)≤T̄<∞`; retain positive `a,b,c,d,e,f,g` and admissible initial states.

## Invariance, global existence, and information bound — PROVED_ANALYTIC

The three boundary checks are unchanged because the input enters the R and Γ equations with a nonnegative coefficient. In particular,

`Γ(t)≤Γ(0)e^(−gt)+((e+fT̄)/g)(1−e^(−gt))`.

Compactness and local Lipschitz continuity imply global existence. The information bound is uniform over all inputs in `[0,T̄]`.

## Order comparison and persistent forcing — PROVED_ANALYTIC

The vector field is cooperative in the state, and is nondecreasing in `T` on the physical set (`∂R'/∂T=aΓ(1−R)≥0`, `∂Γ'/∂T=f>0`). If two inputs satisfy `T₁(t)≤T₂(t)` and share ordered initial states, their solutions preserve that order.

For bounded `T`, define `T_- = liminf T(t)` and `T_+ = limsup T(t)`. Comparison after a sufficiently late time with constant inputs `max(0,T_-−ε)` and `T_++ε`, followed by the constant-input convergence theorem and continuity of `E(T)`, gives componentwise bounds

`E_i(T_-) ≤ liminf x_i(t) ≤ limsup x_i(t) ≤ E_i(T_+)`.

If `T(t)→T∞`, these bounds squeeze the state to `E(T∞)`. When `T∞=0`, use `E(0)=0` and `E(ε)→0`; no positive-input equilibrium argument is applied at zero.

No equilibrium-convergence claim is made for arbitrary periodic or oscillatory input. The simulated periodic case has nonzero late-time variation.

## Finite-time perturbation estimate — CONDITIONAL

Let `M=max(Γ(0),(e+fT̄)/g)`, and compare two trajectories on the same physical box. An infinity-norm Lipschitz bound is

`L=max(b+aT̄(M+1), 2c+d, e+g)`, `G=max(aM,f)`.

Then for `0≤t≤t_f`,

`||x₁(t)−x₂(t)||∞ ≤ e^(Lt)||x₁(0)−x₂(0)||∞ + G∫₀ᵗ e^(L(t−s))|T₁(s)−T₂(s)| ds`.

This finite-horizon Grönwall bound can grow with time; it is not an input-to-state stability estimate. If `a c e T̄ < b d g`, the weighted contraction argument gives a decaying convolution bound and incremental input-to-state stability. The nominal parameter set does not meet that sufficient condition.
