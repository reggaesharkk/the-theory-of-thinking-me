# Variable-input proof details

Let `T:[0,∞)→[0,T̄]` be continuous. Boundary signs and the comparison scalar equation
`Γ'≤e+fT̄−gΓ` give forward invariance, global continuation, and the uniform bound stated in `docs/VARIABLE_INPUT_THEOREMS.md`.

For ordered inputs and states, the Jacobian is Metzler and `F(x,T₂)−F(x,T₁)` is componentwise nonnegative whenever `T₂≥T₁`. The cooperative comparison theorem therefore orders the corresponding solutions.

To obtain persistent-forcing bounds, fix `ε>0`. Eventually
`max(0,T_-−ε)≤T(t)≤T_++ε`. Start constant-input comparison at that finite time with the same state. Each bounding constant-input solution converges to its unique equilibrium. Take componentwise `liminf`/`limsup`, then let `ε↓0`; continuity of `E(T)` at positive `T` and at `0` yields the result. The zero-input limit can also be checked directly from the triangular cascade `R'=-bR`, `Ψ'=cR(1−Ψ)−dΨ`, `Γ'=eΨ−gΓ`.

For finite-time perturbations, the physical set and the information envelope bound all states by `M=max(Γ0,(e+fT̄)/g)`. Row sums of absolute state-Jacobian entries are bounded by `max(b+aT̄(M+1),2c+d,e+g)`. Input derivatives in infinity norm are bounded by `G=max(aM,f)`. Applying Grönwall to the difference equation proves the stated estimate. The exponential factor is a finite-horizon upper bound, not a stable gain. Under the strict weighted-contraction condition, use the same three cyclic weights as in the constant-input proof to replace growth by `e^(−ηt)` and obtain a genuine incremental input-to-state estimate.
