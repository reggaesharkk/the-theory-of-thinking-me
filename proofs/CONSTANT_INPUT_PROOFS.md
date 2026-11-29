# Constant-input proof details

Let `h(R)=cR/(cR+d)` and `G(R)=(e h(R)+fT)/g`. At a physical equilibrium, `Ψ=h(R)`, `Γ=G(R)`, and the remaining scalar equation is

`F(R)=aT G(R)(1−R)−bR=0`.

The cleared identity is
`g(cR+d)F(R)=−P(R)`, with `P=AR²+BR+C` from `docs/CONSTANT_INPUT_THEOREMS.md`. The multiplier is strictly positive for `R∈[0,1]`. Since `A>0` and `C<0`, the roots of `P` have opposite signs; the positive root is in `(0,1)` because `P(0)<0<P(1)`. Thus the scalar physical root is unique, and
`F_R(R*)=−P_R(R*)/[g(cR*+d)]<0`.

## Strict parameter derivatives

Implicit differentiation gives `R*_p=−F_p/F_R`. At fixed `R`, `h_R=cd/(cR+d)^2>0`, `h_c=Rd/(cR+d)^2>0`, and `h_d=−cR/(cR+d)^2<0`. Also `G_e=h/g>0`, `G_f=T/g>0`, `G_g=−(eh+fT)/g²<0`, and the direct `T` derivative of `e h+fT` is `f>0`. Substitution into `F` yields strict signs:

| Parameter | `R*` | `Ψ*` | `Γ*` | `R*Ψ*` |
|---|---:|---:|---:|---:|
| `a,c,e,f,T` | increases | increases | increases | increases |
| `b,d,g` | decreases | decreases | decreases | decreases |

For `Ψ*`, include its direct `c,d` derivatives as well as the mediated change through `R*`. For `Γ*`, include the direct `e,f,g,T` terms and the mediated change through `Ψ*`; all contributions have the displayed strict sign. These statements require every listed coefficient and `T` to be positive. `Π=1−D(U,C(U))` is not one of these ODE coordinates.

## Weak and strong limits

As `T↓0`, expansion of the exact polynomial at its small positive root gives
`R* ~ (af/(bg))T²`, `Ψ* ~ (caf/(bdg))T²`, `Γ* ~ (f/g)T`, and
`R*Ψ* ~ (c a² f²/(b² g² d))T⁴`.

As `a→∞` with other parameters fixed, `Γ*≥fT/g>0` and the R equilibrium identity imply `R*→1`; hence `Ψ*→c/(c+d)` and `Γ*→(e c/(c+d)+fT)/g`. As `c→∞`, `Ψ*→1`, and
`R*→aT(e+fT)/(bg+aT(e+fT))`, `Γ*→(e+fT)/g`. Joint `a,c→∞` gives `R*Ψ*→1`. As `T→∞`, `Γ*~fT/g`, `R*→1`, and `Ψ*→c/(c+d)`; the unbounded `Γ*` shows why a uniform bound needs bounded input.

Degenerate limits change the equilibrium structure. At `T=0`, the unique equilibrium is zero. If `a=0`, then `(R*,Ψ*,Γ*)=(0,0,fT/g)`. If `c=0`, then `Ψ*=0`, `Γ*=fT/g`, and `R*=afT²/(bg+afT²)`. If `d=0` while the other coefficients are positive, the equilibrium has `Ψ*=1`, `Γ*=(e+fT)/g`, and `R*=aT(e+fT)/(bg+aT(e+fT))`. If `b=0`, the positive-input equilibrium has `R*=1`, `Ψ*=c/(c+d)`, and `Γ*=(eΨ*+fT)/g`. If `f=0`, zero is always an equilibrium; a positive equilibrium exists exactly when `a c e T> b d g`, with `R*=(a c e T−b d g)/(a c e T+b g c)` and `Ψ*=cR*/(cR*+d)`. Equality is a zero-state threshold. If `g=0`, positive input generally prevents a finite information equilibrium. These cases are not covered by the strict-positive theorem.
