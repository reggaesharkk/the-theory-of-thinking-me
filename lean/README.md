# Lean and Mathlib verification

The project pins Lean `4.35.0` and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (tag `v4.35.0`). The native WSL2 ARM64 toolchain builds both `TheoryOfMe` and `TheoryOfMeMathlib`. The complete final build transcript and `#print axioms` output are recorded in `../receipts/phase2b_lean_build_2026-11-30.txt`.

The core file checks two exact endpoint signs for the nominal equilibrium polynomial and one distributive identity. The Mathlib file checks 18 declarations: real endpoint signs, an equilibrium-elimination identity, uniqueness of a nonnegative quadratic root under its stated sign assumptions, a scalar Schur-slope identity, fast-block principal-minor inequalities, generic reconstruction identities, a pseudometric reconstruction lower bound, and eight inward-pointing boundary faces for the declared vector field.

The Mathlib real-number declarations report Lean's standard dependencies `propext`, `Classical.choice`, and `Quot.sound`; the generic reconstruction identities have no reported axioms. The core signs have no reported axioms, and the distributive theorem reports `propext`. The final source scan found no custom axioms or proof placeholders.

These are algebraic and boundary-sign certificates. No Lean declaration formalizes the nonsingular M-matrix theorem, a continuous-time ODE theorem, equilibrium convergence, parameter sensitivity, or the endogenous threshold itself. See `../docs/FORMAL_PROOF_LEDGER.md` for declaration-level assumptions and formalization limits.