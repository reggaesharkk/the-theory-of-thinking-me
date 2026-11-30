# Formal proof ledger

Toolchain: Lean `4.35.0` (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), native `aarch64-unknown-linux-gnu` on WSL2 ARM64. The project pins Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (tag `v4.35.0`). The default core target and optional `TheoryOfMeMathlib` target both built successfully; the final Mathlib target replay exited 0 after fetching the required cache.

| Declaration | Statement / assumptions | File | Status and axioms |
|---|---|---|---|
| `nominal_polynomial_at_zero_negative` | For integer-scaled nominal polynomial `Q(r)=4470r²−3291r−360`, `Q(0)<0` | `lean/TheoryOfMe.lean` | `LEAN_KERNEL_CHECKED`; no axioms reported |
| `nominal_polynomial_at_one_positive` | Same polynomial, `Q(1)>0` | `lean/TheoryOfMe.lean` | `LEAN_KERNEL_CHECKED`; no axioms reported |
| `distributive_four_term_identity` | Natural-number distributivity `(a+b)(c+d)=ac+ad+bc+bd` | `lean/TheoryOfMe.lean` | `LEAN_KERNEL_CHECKED`; `#print axioms` reports `propext` |
| `nominal_polynomial_at_zero_negative_real` | Real-valued nominal polynomial sign at zero | `lean/TheoryOfMeMathlib.lean` | `LEAN_KERNEL_CHECKED`; `#print axioms`: `propext`, `Classical.choice`, `Quot.sound` |
| `nominal_polynomial_at_one_positive_real` | Real-valued nominal polynomial sign at one | `lean/TheoryOfMeMathlib.lean` | `LEAN_KERNEL_CHECKED`; same axiom dependencies |
| `nominal_equilibrium_elimination_identity` | Real-valued nominal equilibrium elimination identity for `r≥0` | `lean/TheoryOfMeMathlib.lean` | `LEAN_KERNEL_CHECKED`; same axiom dependencies |
| `quadratic_has_at_most_one_nonnegative_root` | Generic quadratic root uniqueness given `A>0`, `C<0`, and two nonnegative roots | `lean/TheoryOfMeMathlib.lean` | `LEAN_KERNEL_CHECKED`; same axiom dependencies |

The four real-valued declarations use Lean's standard real-number construction and report the listed foundational axioms. No custom axiom, `sorry`, or `admit` is used in the checked source. The polynomial signs verify endpoint values, while the generic root lemma and elimination identity establish algebraic facts under their stated assumptions. No declaration formalizes positivity of the ODE equilibrium root, forward invariance, cooperative comparison, convergence, parameter sensitivity, or the endogenous threshold. Those arguments remain in the analytic proof documents and exact-arithmetic scripts.

Exact `#print axioms` output is preserved in `receipts/lean_core_check_2026-11-29.txt` and `receipts/lean_mathlib_success_2026-11-30.txt`. The first pre-cache attempt is retained as a historical failed receipt in `receipts/lean_mathlib_attempt_2026-11-29.txt`.
