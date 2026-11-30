# Lean and Mathlib verification

The project pins Lean `4.35.0` and Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (tag `v4.35.0`). Both the default `TheoryOfMe` core target and optional `TheoryOfMeMathlib` target build successfully with native WSL2 ARM64 Lean. The Mathlib cache contained 893 downloaded and decompressed files. The final Mathlib target build exited 0.

`TheoryOfMe.lean` checks two exact endpoint signs for the nominal equilibrium polynomial and one distributive identity. `TheoryOfMeMathlib.lean` checks real-valued endpoint signs, a real equilibrium-elimination identity, and a generic quadratic-root uniqueness lemma. The four Mathlib declarations report dependencies on `propext`, `Classical.choice`, and `Quot.sound` under `#print axioms`.

These results are algebraic certificates only. No Lean declaration formalizes ODE invariance, equilibrium convergence, parameter sensitivity, or the endogenous threshold. See `../docs/FORMAL_PROOF_LEDGER.md` and the dated build receipts in `../receipts/`.
