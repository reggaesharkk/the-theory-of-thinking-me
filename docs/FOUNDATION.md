# Foundation 01 — the constant-input dynamical system

This note concerns the three equations in Section 3 of the original manuscript, not the physical hypothesis that a universe can generate its own cause.

## Model

Let all seven coefficients a,b,c,d,e,f,g and the constant T be strictly positive. On D = [0,1] × [0,1] × [0,∞), define

$$
\dot R=aT\Gamma(1-R)-bR,\quad
\dot\Psi=cR(1-\Psi)-d\Psi,\quad
\dot\Gamma=e\Psi+fT-g\Gamma.
$$

## Theorem 1 — global well-posedness and boundedness

Every initial state in D has a unique solution for all nonnegative time and remains in D.

**Proof.** The polynomial vector field is locally Lipschitz. On the lower faces R=0, Ψ=0, Γ=0 the corresponding components are nonnegative. On R=1 and Ψ=1 they are -b and -d. For any M ≥ max(Γ(0),(e+fT)/g), the Γ component at Γ=M is nonpositive. Hence the closed box [0,1]² × [0,M] is forward invariant by the inward-pointing boundary criterion. A bounded solution of this locally Lipschitz autonomous ODE cannot have a finite maximal forward time. ∎

## Theorem 2 — unique equilibrium

The unique equilibrium in D has 0<R*<1, 0<Ψ*<1 and Γ*>0.

**Proof.** At equilibrium

$$
\Psi_*=\frac{cR_*}{cR_*+d},\qquad
\Gamma_*=\frac{e\Psi_*+fT}{g}.
$$

Write x=R*. Substitution into the first equation yields Ax²+Bx+C=0, where

$$
A=c[gb+aT(e+fT)],\quad
B=gbd-aT[c(e+fT)-dfT],\quad
C=-afT^2d.
$$

A>0 and C<0 imply two distinct real roots of opposite signs. The polynomial at zero is C<0, and at one equals gb(c+d)>0. Its positive root lies in (0,1). The displayed formulas determine the remaining components uniquely and place them inside their asserted ranges. All denominators are positive, so substitution is reversible. ∎

## Theorem 3 — global asymptotic convergence in D

Every solution in D converges to the unique equilibrium.

**Proof.** Choose M as above. On the invariant box, all off-diagonal derivatives of the vector field are nonnegative: aT(1-R), c(1-Ψ), and e are the only potentially nonzero ones. Thus the flow preserves componentwise order by the comparison theorem for cooperative ODEs.

Let L(t) be the trajectory from (0,0,0) and U(t) the trajectory from (1,1,M). Box invariance implies L(h)≥L(0) and U(h)≤U(0) for every h≥0. The semigroup property and order preservation give L(t+h)≥L(t) and U(t+h)≤U(t). Both trajectories have componentwise limits by bounded monotonicity. Continuity of the flow gives, for every s≥0, Φ_s(lim L(t))=lim L(t+s)=lim L(t); the same holds for U. Thus both limits are equilibria, necessarily the same by Theorem 2. Every trajectory in the box lies between L(t) and U(t), so the squeeze theorem establishes convergence. Since M can be chosen for each initial state, this holds throughout D. ∎

This proves global attraction. For Lyapunov stability of the equilibrium, the Jacobian is Metzler and has negative diagonal entries -u,-v,-g, with u=aTΓ*+b, v=cR*+d. Its characteristic polynomial is (λ+u)(λ+v)(λ+g)-aT(1-R*)c(1-Ψ*)e. The loop product divided by uvg equals (1-R*)(1-Ψ*)eΨ*/(eΨ*+fT), which is strictly less than one (by the equilibrium identities). For Re λ≥0 the magnitude of the three-factor product is at least uvg, a contradiction. The Jacobian is Hurwitz, so the equilibrium is locally exponentially stable and hence globally asymptotically stable relative to D.

## Corollary — sensitivity

With all other coefficients fixed, increasing a or c strictly increases R*, Ψ*, and the product R*Ψ*. To see this, define Γ(x)=(e cx/(cx+d)+fT)/g. The scalar equilibrium residual aTΓ(x)(1-x)-bx has the sign opposite to the quadratic above, since g(cx+d)>0. It is positive below the unique positive root and negative above. Raising a or c makes this residual strictly larger at the old root; therefore the new root is strictly larger. The formula for Ψ* then proves the remaining claims.

For fixed positive finite parameters the proxy R*Ψ* is strictly less than one. Taking a and c jointly to infinity with the other positive parameters fixed makes the proxy tend to one, since Γ*≥fT/g and hence R*≥aT(fT/g)/(aT(fT/g)+b), and Ψ*=cR*/(cR*+d). This is a limit of a model proxy, not a statement about cosmological closure.

## Proof status

Analytical derivation supplied with this repository. Not yet independently refereed or Lean-kernel checked. The numerical tests corroborate selected cases, not the general proof. The hypotheses exclude time-dependent T, zero coefficients and additional feedback laws.
