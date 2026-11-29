# Lean and Mathlib verification

The project pins Lean `4.35.0` and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (tag `v4.35.0`). The default `TheoryOfMe` target built successfully with native WSL2 ARM64 Lean. It contains two exact endpoint signs for the nominal equilibrium polynomial and one distributive identity; `#print axioms` reports no axioms for the signs and built-in `propext` for the identity.

`TheoryOfMeMathlib.lean` is an additional source file with real-valued endpoint signs, an equilibrium-elimination identity, and a generic quadratic-root uniqueness lemma. It is exposed as the optional `TheoryOfMeMathlib` library target. It was **not kernel-checked** in this run: the pinned Mathlib checkout has source files but lacks the imported `.olean` cache. `lake env lean TheoryOfMeMathlib.lean` therefore failed with `unknown module prefix 'Mathlib'`. A targeted cache request remained silent and was stopped; no result is claimed for these declarations.

No Lean declaration formalizes the ODE invariance, equilibrium convergence, parameter sensitivity, or endogenous threshold. The declaration-level ledger and command receipts are in `../docs/FORMAL_PROOF_LEDGER.md` and `../receipts/`.
