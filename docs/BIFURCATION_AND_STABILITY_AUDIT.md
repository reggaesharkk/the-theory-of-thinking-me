# Bifurcation and full-system stability audit

## Model and threshold

The endogenous four-dimensional model is

```text
R'     = a*Gamma*T*(1-R) - b*R
Psi'   = c*R*(1-Psi) - d*Psi
Gamma' = e*Psi + f*T - g*Gamma
T'     = alpha*R*Psi*(1-T/Tmax) - beta*T + u
```

The nominal rational parameters are
`(a,b,c,d,e,f,g,Tmax) = (6/5, 7/20, 1, 3/10, 11/20, 1/4, 9/20, 1)`.
The bifurcation calculation fixes `beta=7/20` and writes `k=alpha/beta`.
Parameters are illustrative model constants, not measured quantities.

At a positive equilibrium, the first three equations define a physical state
`x(T)=(R(T),Psi(T),Gamma(T))`. Set

```text
q(T) = R(T)*Psi(T)*(1-T/Tmax)
k(T) = T/q(T)
h(T,k) = beta*(k*q(T)-T)
```

The exact rational/Sturm replay in `proofs/ENDOGENOUS_THRESHOLD_CERTIFICATE.md`
isolates the unique stationary point of `k(T)` on `0<T<Tmax`. The critical
intervals are
`Tcrit in [0.2290853819477, 0.2290853819478]`,
`kcrit in [1.34048154236, 1.34048154237]`, and, at `beta=0.35`,
`alphacrit in [0.469168539826, 0.4691685398295]`.
Since `k(T)` tends to positive infinity at both endpoints and has one stationary
point, it has one global minimum. Thus the nominal model has no positive
equilibrium below threshold, one fold equilibrium at threshold, and two positive
equilibria above threshold.

## Fast block and Schur complement

At a positive equilibrium, the fast three-state Jacobian block is

```text
A = [[-u, 0,  p],
     [ z,-v,  0],
     [ 0, e, -g]],

u = a*T*Gamma+b,  v = c*R+d,
p = a*T*(1-R),     z = c*(1-Psi).
```

All off-diagonal entries are nonnegative, and at an interior equilibrium the
cycle coefficients `p,z,e` are positive, so `A` is irreducible Metzler. Its
proper principal minors are positive. The equilibrium identities also give

```text
p*z*e/(u*v*g) = (1-R)*(1-Psi)*e*Psi/(e*Psi+f*T) < 1.
det(-A) = u*v*g-p*z*e > 0.
```

Therefore `-A` is a nonsingular M-matrix, `A` is Hurwitz, and `-A^{-1}` is
nonnegative. This fast-block argument applies to any positive coefficient set
for which an interior positive equilibrium exists and the displayed hypotheses
hold; it does not assert a single-fold branch for arbitrary coefficients.

Write the full Jacobian as

```text
J = [[A, v],
     [w^T, delta]].
```

Here `v` is the derivative of the first three rates with respect to `T`, `w^T`
is the derivative of the `T` rate with respect to `(R,Psi,Gamma)`, and `delta`
is its derivative with respect to `T`. The implicit function theorem gives
`x'(T)=-A^{-1}v`. Along the reduced equilibrium branch,
`h(T,k)=F_T(x(T),T;k)`. Its derivative at equilibrium is the scalar Schur
complement

```text
S = delta-w^T*A^{-1}*v = h_T
  = beta*(k*q'(T)-1)
  = -beta*q(T)*k'(T).
  sign expression: -beta q(T)k'(T)
```

For `lambda >= 0`, define

```text
g(lambda) = lambda-delta-w^T*(lambda*I-A)^{-1}*v.
```

The resolvent of the Hurwitz Metzler matrix `A` is nonnegative on this range.
Thus `g'(lambda)=1+w^T*(lambda*I-A)^(-2)*v > 0`, `g(0)=-S`, and
`g(lambda)` tends to positive infinity. The full `J` is irreducible Metzler at
an interior equilibrium, so its spectral abscissa is a simple real Perron
eigenvalue. It follows:

- If `S<0`, then `J` has no nonnegative real eigenvalue; its Perron eigenvalue
  is negative and `J` is Hurwitz. The equilibrium is locally exponentially
  stable.
- If `S>0`, then `g` has a positive real zero, so `J` has a positive real
  eigenvalue. The lower-branch argument does not give an exact count of its other unstable eigenvalues.
- If `S=0`, then `J` has a simple zero eigenvalue. Irreducibility makes it the
  dominant eigenvalue, and every other eigenvalue has strictly negative real
  part.

For the nominal branch, `k'(T)<0` below `Tcrit` and `k'(T)>0` above it. Thus the
lower positive branch has a positive dominant real eigenvalue and the upper
positive branch is Hurwitz. This branch classification is analytic; sampled
floating-point spectra in the JSON are diagnostics only. The same local
Schur/Perron sign criterion applies beyond the nominal coefficients whenever
the stated interior-equilibrium, positive-coupling, and irreducibility
hypotheses hold. The unique-fold result and the global below-threshold
comparison proof remain specific to the nominal coefficient set.

## Fold nondegeneracy

At the fold, `k'(Tcrit)=0`, `q(Tcrit)>0`, and `S=0`. Exact rational interval
arithmetic with rational square-root bounds and second-order automatic
differentiation gives

```text
k''(Tcrit)                in [432843/10000, 432844/10000]
beta*q(Tcrit)             in [59/1000, 8/125]
-beta*q(Tcrit)*k''(Tcrit) in [-14/5, -5/2].
```

For the reduced equation `h(T,k)=beta*(k*q(T)-T)`, the parameter derivative is
`h_k=beta*q(Tcrit)>0`. Differentiating the equilibrium identity
`h(T,k(T))=0` twice at a point where `k'=0` yields
`h_TT=-h_k*k''=-beta*q*k''`, which is strictly negative in the enclosure.
The fast block is invertible, so the scalar reduced coefficients are the
Lyapunov-Schmidt coefficients of the full system.

With the final coordinates normalized to one, a right null vector is
`r=(x'(Tcrit),1)` and a left null vector is
`l^T=(-w^T*A^{-1},1)`. The above bounds imply
`l^T*F_k=h_k>0` and `l^T*D^2F[r,r]=h_TT!=0`. Together with the simple zero
eigenvalue and strict stability of the remaining eigenvalues, these establish
a nondegenerate saddle-node for the nominal system. This does not rely on a
square-free resultant alone.

## Extinction and global behavior

At the extinction equilibrium `E0=(0,0,0,0)`, the Jacobian is triangular with
diagonal `(-b,-d,-g,-beta)`. Hence `E0` is locally exponentially stable for
every positive `alpha,beta`.

For the nominal coefficients and autonomous `u=0`, the physical rectangle is
invariant and the vector field is cooperative. A sufficiently large upper
corner is a supersolution and its orbit decreases to an equilibrium. Below
threshold there is no positive equilibrium; the only equilibrium in the
physical domain is `E0`. Order preservation squeezes every physical trajectory
between the zero solution and that upper orbit, proving global convergence to
extinction below threshold.

Above threshold, `E0` and the upper positive equilibrium are distinct locally
exponentially stable equilibria, while the lower branch is linearly unstable.
This proves local bistability. It does not locate the global basin boundary or
establish hysteresis, global persistence, a periodic-orbit classification, or
an exhaustive basin geometry. Extinction retains a local basin above threshold.

## Evidence classes

- Threshold root counts and fold coefficient intervals: exact rational/Sturm
  and interval-arithmetic replay.
- Fast-block and full-Jacobian sign criterion: analytic proof under the stated
  positive-equilibrium and irreducibility assumptions.
- Nominal global extinction below threshold: cooperative comparison proof for
  autonomous zero input only.
- Branch eigenvalue arrays: floating-point diagnostics, not proof premises.
- Lean files: algebraic identities and boundary inequalities only; no
  continuous-time ODE theorem is represented as Lean-kernel checked.
