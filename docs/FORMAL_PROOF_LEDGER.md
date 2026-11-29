# Formal proof ledger

Toolchain: Lean `4.35.0` (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), native `aarch64-unknown-linux-gnu` on WSL2 ARM64. The package pins Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (tag `v4.35.0`). `lake build` exited 0 for the default `TheoryOfMe` target. The optional Mathlib target did not build because imported Mathlib `.olean` files were unavailable.

| Declaration | Statement / assumptions | File | Status and axioms |
|---|---|---|---|
| `nominal_polynomial_at_zero_negative` | For integer-scaled nominal polynomial `Q(r)=4470r²−3291r−360`, `Q(0)<0` | `lean/TheoryOfMe.lean` | `LEAN_KERNEL_CHECKED` on native WSL2 Lean; no axioms reported |
| `nominal_polynomial_at_one_positive` | Same polynomial, `Q(1)>0` | `lean/TheoryOfMe.lean` | `LEAN_KERNEL_CHECKED` on native WSL2 Lean; no axioms reported |
| `distributive_four_term_identity` | Natural-number distributivity `(a+b)(c+d)=ac+ad+bc+bd` | `lean/TheoryOfMe.lean` | `LEAN_KERNEL_CHECKED`; `#print axioms` reports built-in `propext` |
| `nominal_polynomial_at_zero_negative_real` | Real-valued nominal polynomial sign at zero | `lean/TheoryOfMeMathlib.lean` | Source present; **not checked** because Mathlib imports were unavailable |
| `nominal_polynomial_at_one_positive_real` | Real-valued nominal polynomial sign at one | `lean/TheoryOfMeMathlib.lean` | Source present; **not checked** |
| `nominal_equilibrium_elimination_identity` | Real-valued nominal equilibrium elimination identity for `r≥0` | `lean/TheoryOfMeMathlib.lean` | Source present; **not checked** |
| `quadratic_has_at_most_one_nonnegative_root` | Generic quadratic root uniqueness given `A>0`, `C<0`, and two nonnegative roots | `lean/TheoryOfMeMathlib.lean` | Source present; **not checked** |

The core polynomial signs verify only two endpoint values. The generic root lemma and real-valued identities must not be treated as Lean results until the optional target compiles. No declaration formalizes positivity of the ODE equilibrium root, forward invariance, cooperative comparison, convergence, parameter sensitivity, or the endogenous threshold. Those arguments remain in the analytic proof documents and exact-arithmetic scripts.

Exact core `#print axioms` output and the Mathlib import failure are preserved in `receipts/lean_core_check_2026-11-29.txt` and `receipts/lean_mathlib_attempt_2026-11-29.txt`.
