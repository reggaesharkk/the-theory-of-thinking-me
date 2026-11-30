# Exact endogenous threshold and fold certificate

## Coefficient reduction and stationary point

For the nominal rational coefficients and `Tmax=1`, eliminate `Psi` and
`Gamma` from the positive equilibrium equations. The remaining relation is

```text
P(T,R) = A(T)*R^2+B(T)*R+C(T) = 0
Psi(T) = R(T)/(R(T)+3/10)
k(T) = T/[R(T)*Psi(T)*(1-T)].
```

The physical branch is the unique positive root `R(T)`. Implicit
differentiation gives `R'(T)=-P_T/P_R`. Substitution into the logarithmic
derivative of `k(T)` and elimination against `P` yields the following primitive
integer stationary polynomial, in descending coefficient order:

```text
10816000*T^7 + 98176000*T^6 + 233285440*T^5 + 29572320*T^4
-116782696*T^3 + 31203900*T^2 + 101871*T - 500094.
```

Exact rational Sturm counts give one root on `(0,1)`, isolated in
`[2290853819477/10^13, 2290853819478/10^13]`. The polynomial is square-free,
its derivative has no root in this interval, and the stationary polynomial has
opposite signs at the interval endpoints. Exact algebraic evaluation of the
physical-branch logarithmic derivative gives signs `-1,+1` at the same two
endpoints. Thus this stationary root lies on the physical branch and is a
strict local minimum. Because `k(T)` tends to positive infinity at both
endpoints and this is its only stationary point, it is the unique global
minimum.

## Threshold polynomial and interval

Eliminating `T` between the stationary relation and
`k=T/[R*Psi*(1-T)]` yields the degree-seven threshold polynomial, in descending
coefficient order:

```text
20026353532500*k^7
-2341194001571880*k^6
+69234730098312996*k^5
-44486811092716694*k^4
-105443821764848921*k^3
+51179263693308400*k^2
+15258984723582600*k
-1027908737856000.
```

An exact Sturm count gives one root in
`[33512038559/25000000000, 134048154237/10^11]`, with endpoint signs `-1,+1`.
The factor is square-free. Exact algebraic rectangle bounds on `T` and the
monotone positive root `R(T)` place `k(Tcrit)` strictly inside this interval.
Therefore

```text
Tcrit  in [0.2290853819477, 0.2290853819478]
kcrit  in [1.34048154236, 1.34048154237]
alphacrit at beta=7/20 in [0.469168539826, 0.4691685398295].
```

The executable computes both primitive integer polynomials, exact endpoint
signs, Sturm root counts, square-freeness, and the physical-branch enclosure.
The Phase II-B replay is `evidence/phase2b/threshold_analysis.json`.

## Fold nondegeneracy enclosure

`fold_non_degeneracy_interval` in `experiments/threshold_analysis.py`
propagates exact rational intervals through the positive quadratic root, its
first two implicit derivatives, and the second derivative of `k(T)`. Square
roots are enclosed by rational bounds at scale `10^24`; denominator intervals
are checked to exclude zero. The physical root at the critical T interval is
contained in `[39153703905/10^11, 39153703906/10^11]`.

The certified intervals are

```text
k''(Tcrit)                   in [432843/10000, 432844/10000]
beta*q(Tcrit)                in [59/1000, 8/125]
-beta*q(Tcrit)*k''(Tcrit)    in [-14/5, -5/2].
```

The parameter coefficient is strictly positive and the reduced quadratic
coefficient is strictly negative. The analytic Schur-complement proof in
`docs/BIFURCATION_AND_STABILITY_AUDIT.md` establishes a simple dominant zero
eigenvalue and strict stability of the remaining modes, completing the
nominal full-system saddle-node nondegeneracy argument. The result is not
inferred from a square-free resultant alone.

The polynomial root counts and fold enclosures use exact rational arithmetic
and rational interval propagation. Off-fold equilibrium coordinates and
eigenvalue arrays are floating-point diagnostics only. No Lean ODE theorem is
claimed.
