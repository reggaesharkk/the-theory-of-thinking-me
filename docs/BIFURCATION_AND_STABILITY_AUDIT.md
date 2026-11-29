# Bifurcation and stability audit

For state `(R,Ψ,Γ,T)`, the four-dimensional Jacobian is

```
[-aTΓ−b,        0, aT(1−R),       aΓ(1−R)]
[ c(1−Ψ), −cR−d,       0,                0]
[       0,      e,      −g,                f]
[ αΨ(1−T/Tmax), αR(1−T/Tmax), 0, −αRΨ/Tmax−β]
```

At extinction the eigenvalues are exactly `−b,−d,−g,−β`. The extinction state therefore remains locally exponentially stable, including when the positive branch exists.

For `β=.35`, `Tmax=1`, and the supplied illustrative coefficients, exact polynomial elimination isolates a single positive-equilibrium fold at the threshold in `ENDOGENOUS_FEEDBACK_THEORY.md`. The sampled four-dimensional eigenvalues at `k=1.5` are:

- lower positive branch: `0.0637327`, `−0.757386±0.309460i`, `−0.468372` (one unstable direction; numerical saddle classification);
- upper positive branch: `−0.0921137`, `−0.953823±0.293232i`, `−0.532066` (numerically locally stable);
- fold sample: eigenvalues near `0`, `−0.493566`, `−0.838598±0.306088i` (numerical nonhyperbolic fold candidate).

The eigenvalues are floating-point diagnostics, not interval-certified spectra. A simple minimum of `k(T)` yields the scalar saddle-node geometry; full-system nondegeneracy also needs nonzero parameter transversality and a nonzero quadratic coefficient along the center direction. Those quantities have not yet been certified in the repository. Critical slowing down, hysteresis, and basin boundaries are therefore open.

The endogenous Jacobian is Metzler in the physical box. Standard cooperative-system results rule out nonconstant attracting periodic orbits under their hypotheses; they do not rule out every periodic orbit in every cooperative system. No stable cycle was detected in the bounded simulations. There is no certified Hopf bifurcation on the sampled positive branches. A scalar branch plot alone is not a full stability proof.
