# Constant-input theorems

Let `a,b,c,d,e,f,g>0`, `T>0`, and

`R' = a Γ T(1−R)−bR`, `Ψ' = cR(1−Ψ)−dΨ`, `Γ' = eΨ+fT−gΓ`.

Assume `0≤R(0),Ψ(0)≤1` and `Γ(0)≥0`.

## Forward invariance, existence, and information bound — PROVED_ANALYTIC

At `R=0`, `R'=aΓT≥0`; at `R=1`, `R'=−b<0`. At `Ψ=0`, `Ψ'=cR≥0`; at `Ψ=1`, `Ψ'=−d<0`. At `Γ=0`, `Γ'=eΨ+fT≥0`. Thus the physical set is forward invariant. The scalar comparison inequality `Γ'≤e+fT−gΓ` gives

`Γ(t)≤Γ(0)e^(−gt)+((e+fT)/g)(1−e^(−gt))`.

The solution stays in a compact set, so the locally Lipschitz vector field has a global forward solution. The same expression supplies a uniform absorbing bound after any fixed positive time.

## Exact equilibrium and quadratic — EXACT_ARITHMETIC_VERIFIED

At equilibrium, the second and third equations give

`Ψ*=cR*/(cR*+d)`, `Γ*=(eΨ*+fT)/g`.

Substitution into the first equation yields `P(R*)=AR*²+BR*+C=0`, where

`A=c[gb+aT(e+fT)]`,
`B=gbd−aT[c(e+fT)−dfT]`,
`C=−afdT²`.

The exact identity checked in `experiments/exact_checks.py` is
`g(cR+d)(aΓT(1−R)−bR)=−(AR²+BR+C)` after the equilibrium substitutions for `Ψ` and `Γ`. Since `A>0`, `C<0`, the polynomial has one positive and one negative real root. `P(0)=C<0` and `P(1)=gbc+gbd>0`, hence the unique positive root is in `(0,1)`. The denominators `g>0` and `cR*+d>0` are strict. For `T=0`, the unique equilibrium is `(0,0,0)`; the positive-input formulas extend continuously to that limit.

## Global attraction and local stability — PROVED_ANALYTIC

The Jacobian is Metzler on the physical set: its only potentially nonzero off-diagonal entries are `aT(1−R)`, `c(1−Ψ)`, and `e`, all nonnegative. The origin `L=(0,0,0)` is a subsolution because `F(L)=(0,0,fT)≥0`. For any finite initial `Γ0`, choose `U=(1,1,max{Γ0,(e+fT)/g})`; then `F(U)≤0`. Cooperative comparison traps every trajectory between the monotone trajectories from `L` and `U`. Both are bounded and monotone. Their limits are equilibria, and uniqueness forces both limits to equal `E(T)`. This proves global attraction from every admissible state.

Global attraction alone is not Lyapunov stability. At the positive equilibrium put `p=b+aTΓ*`, `q=cR*+d`, `m=aT(1−R*)`, `n=c(1−Ψ*)`. The characteristic polynomial is

`λ³+(p+q+g)λ²+(pq+pg+qg)λ+(pqg−mne)`.

Equilibrium identities imply `p=aTΓ*/R*`, `q=cR*/Ψ*`, and
`pqg=aTc(e+fT/Ψ*) > aTce(1−R*)(1−Ψ*)=mne`.
All cubic coefficients are positive and the Routh–Hurwitz inequality is strict, so the equilibrium is Hurwitz and locally exponentially stable. Together with global attraction this gives global asymptotic stability.

## Quantitative convergence and scope

A sufficient global contraction condition on the whole invariant box is
`a c e T < b d g`. Choose positive weights with `aT wΓ/wR < b`, `c wR/wΨ < d`, and `e wΨ/wΓ < g`; such weights exist exactly when the displayed strict product condition holds. The weighted infinity logarithmic norm is then bounded above by a negative constant. This is sufficient, not necessary. It fails at the nominal coefficients.

At any fixed parameter vector, local exponential convergence follows from the Hurwitz Jacobian; a certified rate requires an explicit norm and nonlinear neighborhood bound. No global error-from-residual estimate is claimed. Sensitivities, limiting regimes, and degeneracies are summarized in `proofs/CONSTANT_INPUT_PROOFS.md`.
