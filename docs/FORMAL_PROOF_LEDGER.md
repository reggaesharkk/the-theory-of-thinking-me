# Formal proof ledger

## Toolchain and build

The project pins Lean `4.35.0` (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`) and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (`v4.35.0`). The native WSL2 ARM64 build replays both `TheoryOfMe` and `TheoryOfMeMathlib`. The exact `#print axioms` output is in `receipts/phase2b_lean_build_2026-11-30.txt`; an initial failed Phase II-B compile and its correction are preserved in `receipts/phase2b_lean_failed_attempt_2026-11-30.txt`.

## Declarations

| Declaration | Statement and assumptions | File | Kernel result and axiom dependencies |
| --- | --- | --- | --- |
| `nominal_polynomial_at_zero_negative` | For `Q(r)=4470*r^2-3291*r-360`, `Q(0)<0` | `lean/TheoryOfMe.lean` | Checked; no axioms reported |
| `nominal_polynomial_at_one_positive` | Same `Q`, `Q(1)>0` | `lean/TheoryOfMe.lean` | Checked; no axioms reported |
| `distributive_four_term_identity` | `(a+b)*(c+d)=a*c+a*d+b*c+b*d` for naturals | `lean/TheoryOfMe.lean` | Checked; `propext` |
| `nominal_polynomial_at_zero_negative_real` | The real-valued nominal equilibrium polynomial is negative at zero | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `nominal_polynomial_at_one_positive_real` | The same real polynomial is positive at one | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `nominal_equilibrium_elimination_identity` | For `r>=0`, the nominal equilibrium expression equals the negative eliminated polynomial after the declared rational substitution | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `quadratic_has_at_most_one_nonnegative_root` | For `A>0`, `C<0`, and two nonnegative roots of `A*r^2+B*r+C`, the roots are equal | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `schur_scalar_slope_identity` | If `q!=0`, `k=T/q`, and `k'=(q-T*q')/q^2`, then `beta*(k*q'-1)=-beta*q*k'` | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `fast_block_principal_minors_positive` | Positive `u,v,g`, nonnegative `p,z,e`, and `p*z*e<u*v*g` imply positive 2-by-2 principal products and `u*v*g-p*z*e>0` | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `reconstruction_observation_preserving` | For a consistent selector `s`, `O(C_B(U))=O(U)` | `lean/TheoryOfMeMathlib.lean` | Checked; no axioms reported |
| `reconstruction_idempotent_of_consistent` | Under the same consistency assumption, `C_B(C_B(U))=C_B(U)` | `lean/TheoryOfMeMathlib.lean` | Checked; no axioms reported |
| `metric_two_target_lower_bound` | In a pseudometric, `D(U,V)/2 <= max(D(U,W),D(V,W))` | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `indistinguishable_reconstruction_lower_bound` | If `O(U)=O(V)`, every deterministic selector reconstruction has worst endpoint error at least `D(U,V)/2` | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_R_lower_face_inward` | If `a,T,Gamma>=0`, the R rate at `R=0` is nonnegative | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_R_upper_face_inward` | If `b>0`, the R rate at `R=1` is negative | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_Psi_lower_face_inward` | If `c,R>=0`, the Psi rate at `Psi=0` is nonnegative | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_Psi_upper_face_inward` | If `d>0`, the Psi rate at `Psi=1` is negative | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_Gamma_lower_face_inward` | If `e,f,Psi,T>=0`, the Gamma rate at `Gamma=0` is nonnegative | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_Gamma_upper_face_inward` | If `e,f>=0`, `Psi<=1`, `T<=Tmax`, and `e+f*Tmax<=g*M`, the Gamma rate at `Gamma=M` is nonpositive | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_T_lower_face_inward` | If `alpha>=0`, `Tmax>0`, `R,Psi,u>=0`, the T rate at `T=0` is nonnegative | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |
| `endogenous_T_upper_face_inward` | If `Tmax>0` and `u<=beta*Tmax`, the T rate at `T=Tmax` is nonpositive | `lean/TheoryOfMeMathlib.lean` | Checked; `propext`, `Classical.choice`, `Quot.sound` |

The Mathlib real-number declarations report Lean's standard real-number dependencies shown above; the two generic reconstruction identities do not depend on axioms. No custom axioms, `sorry`, `admit`, `sorryAx`, or `native_decide` occur in the final Lean source. The failed first attempt temporarily produced `sorryAx` in its build output because three proofs did not elaborate; those errors were fixed before the successful replay and are retained as a failed receipt.

## Formalization boundary

This ledger records algebraic identities, a scalar Schur-slope relation, sufficient fast-block principal-minor inequalities, reconstruction identities, a pseudometric lower bound, and the model's boundary-face signs. It does **not** formalize a nonsingular M-matrix theorem, the existence of the physical quadratic root, all equilibrium coordinate bounds, the extinction characteristic polynomial, or any continuous-time ODE theorem. The equilibrium, cooperative comparison, full Jacobian stability, and fold nondegeneracy results are analytic proofs in the research documents and exact arithmetic certificates, not Lean ODE theorems.
