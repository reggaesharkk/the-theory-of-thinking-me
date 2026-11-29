# Exact endogenous threshold certificate

For the supplied rational coefficients and `Tmax=1`, set
`P(T,R)=A(T)R²+B(T)R+C(T)` using the constant-input formula. The positive branch is the unique positive root `R(T)`; `Ψ(T)=R/(R+0.30)` and `k(T)=T/[RΨ(1−T)]`.

Implicit differentiation gives `R' = −P_T/P_R`. The numerator of `d(log k)/dT` after substitution is eliminated against `P`. The primitive stationary eliminant is

`10816000T^7 + 98176000T^6 + 233285440T^5 + 29572320T^4 − 116782696T^3 + 31203900T² + 101871T − 500094`.

Exact rational Sturm counts establish one root on `(0,1)`, isolated in `[2290853819477/10^13, 2290853819478/10^13]`; the eliminant is square-free and its derivative has no root in that interval. Exact algebraic evaluations of the physical-branch logarithmic derivative have signs `−,+` at these endpoints, so the candidate is on the positive branch and is a minimum. Since `k(T)→∞` at both endpoints and there are no other stationary candidates, it is the unique minimum.

Eliminating `T` between the stationary condition and the equation `k=T/[RΨ(1−T)]` gives the isolated degree-seven factor

`20026353532500k^7 − 2341194001571880k^6 + 69234730098312996k^5 − 44486811092716694k^4 − 105443821764848921k^3 + 51179263693308400k² + 15258984723582600k − 1027908737856000`.

Its exact Sturm count is one in `[33512038559/25000000000, 134048154237/10^11]`; its endpoint signs are `−,+`, and it is square-free. Exact algebraic rectangle bounds on `T` and the monotone positive root `R(T)` place the physical `k(Tcrit)` inside this interval. Thus `kcrit∈[1.34048154236,1.34048154237]`; for `β=7/20`, `αcrit∈[0.469168539826,0.4691685398295]`.

The executable checks and machine-readable coefficients are in `experiments/threshold_analysis.py` and the refreshed `evidence/results.json`. The isolations use exact rational arithmetic; branch coordinates and four-dimensional spectra away from the algebraic threshold are floating-point diagnostics. The polynomial establishes branch count, not the stability of all branches.
