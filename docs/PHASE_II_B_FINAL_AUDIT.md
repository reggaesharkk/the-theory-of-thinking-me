# Phase II-B final research audit

**Recorded:** 30 November 2026 (Asia/Calcutta)  
**Research workspace:** D:  
**Publication status:** privacy and third-party review cleared the three author-authorized foundational manuscripts; the original PDFs and a separately labeled cosmology display derivative are included. Both manifests are regenerated and verified. Exact-head x86-64 CI passed on publication commit 1bb06ccd24b99a45399ae2ad8b94d25322b89634 (Actions run 46438915421; both jobs succeeded). This audit and manifest record is a documentation-only follow-up and requires a fresh current-head CI check before merge. PR #1 is ready for review; no reviewer approval has been recorded and it is not merged.

## Executive result

Phase II-B closes the nominal four-dimensional model's local full-Jacobian branch classification and proves a nondegenerate saddle-node using exact rational interval enclosures. It also corrects the finite-machine semantics to a deterministic Moore machine and replaces a disputed recursion-only example with an exact rooted-metric counterexample and exhaustive observation-class limits for the declared 5,832-table family.

The strongest new result is the combination of (1) a Schur/Perron criterion that determines full-system stability from the scalar reduced equilibrium slope, and (2) an exact enclosure proving fold curvature, transversality, a nonzero quadratic coefficient, and strict stability of the other fold modes. The formal Lean development checks supporting algebra and boundary inequalities; it does not claim to formalize the continuous-time ODE theorem.

## Source custody and historical evidence

All five supplied originals were read, preserved byte-for-byte in the private local archive, and rehashed independently with Windows PowerShell `Get-FileHash` and Python `hashlib.sha256`. Python also compared each source with its archived copy. The independent results agree:

| Neutral source alias | Bytes | SHA-256 |
|---|---:|---|
| manuscript PDF | 430,089 | `2e90af3d67d54c3b6b6248f2f0db0fc4ca8bb0bf7f6444b0a7ec90952def4601` |
| Ubuntu setup and script | 3,301 | `f0ae0583fc7ffd6d499e38d85acbd454a8a3f947defb2bc19ce2b0fa6b638cf1` |
| Ubuntu execution transcript | 4,915 | `a6945aebdeaa02de97cc8f00c7711221ecf267b728ec754b7731bd74825b865a` |
| PowerShell verification script | 4,140 | `6ae25f4f288445f0cdb307f0a6bb7fbef92fd04b35e2c4354d654b0c93370423` |
| PowerShell 5.1 transcript | 6,327 | `ebb1179315dbfb8d0e1923254584e7bf1f596540502d7b9d25cf543ea5963430` |

The dated receipt is `receipts/source_hash_verification_2026-11-30.txt`. The public package contains only four sanitized historical script/transcript transcriptions, clearly labeled as derivatives. Account and device prompts were removed; the originals remain private. Historical outputs and later corrections are separately identified in the chronology and receipts.

After the Phase II source audit, three foundational manuscripts were added and reviewed in full: the 11-page cosmology manuscript, the three-page Operationalizing Ψ proposal, and the 13-page Book IV v0.1. Their original bytes are published under original/ with author authorization and All Rights Reserved. The cosmology original remains byte-for-byte unchanged; a separately labeled display derivative documents its two rendering repairs. Every page, equation, figure, and table was visually reviewed. The source PDF has a ZapfDingbats missing-glyph defect and a table-cell overflow; it does not reference ArialUnicode. The Ψ proposal and Book IV rendered legibly. See docs/FOUNDATIONAL_MANUSCRIPTS.md and docs/PDF_PUBLICATION_DECISION.md. The four raw execution scripts/transcripts remain private.

## Endogenous equilibrium and stability

The exact threshold replay uses the original illustrative coefficients and fixes `beta=0.35`, with `k=alpha/beta`. It isolates `Tcrit` in `[0.2290853819477, 0.2290853819478]`, `kcrit` in `[1.34048154236, 1.34048154237]`, and `alphacrit` in `[0.469168539826, 0.4691685398295]`. The branch function has one interior stationary point and tends to positive infinity at both endpoints, giving one fold for this nominal parameter set.

At an interior positive equilibrium, the three-state Jacobian block is irreducible Metzler. Its principal-minor relations and equilibrium identities give `u*v*g-p*z*e>0`; therefore `-A` is a nonsingular M-matrix and `A` is Hurwitz. With `J=[[A,v],[w^T,delta]]`, the implicit derivative is `x'(T)=-A^{-1}v`, and the Schur scalar satisfies `S=delta-w^T*A^{-1}v=h_T=-beta*q(T)*k'(T)`. A monotone resolvent/Perron argument establishes:

- `S<0`: `J` is Hurwitz and the equilibrium is locally exponentially stable.
- `S>0`: `J` has a positive real eigenvalue. No exact count of the remaining unstable eigenvalues is claimed.
- `S=0`: zero is a simple dominant eigenvalue and all other eigenvalues have strictly negative real parts, under the stated irreducibility hypotheses.

The exact interval certificate gives `k''(Tcrit)` in `[432843/10000, 432844/10000]`, `beta*q(Tcrit)` in `[59/1000, 8/125]`, and the reduced quadratic coefficient `-beta*q*k''` in `[-14/5,-5/2]`. Parameter transversality is strictly positive. Together with the simple zero mode and strict stability of the other modes, this establishes a nondegenerate saddle-node for the nominal system. Floating-point eigenvalues in the JSON are diagnostics, not proof premises.

The extinction equilibrium is locally exponentially stable for all positive `alpha,beta`. Below threshold, global convergence to extinction is proved for the nominal coefficients with autonomous zero input using invariance, cooperativity, and an upper supersolution. Above threshold, extinction and the upper positive equilibrium are locally attracting, while the lower positive branch is unstable. The basin boundary, global persistence, and complete basin geometry above threshold remain open; extinction retains its own basin. The local Schur/Perron sign criterion extends to other coefficient sets satisfying the stated interior-equilibrium and irreducibility assumptions. The unique-fold and below-threshold global comparison results are nominal-coefficient results.

The full derivation and proof boundary are in `docs/BIFURCATION_AND_STABILITY_AUDIT.md`; exact enclosures and root counts are in `proofs/ENDOGENOUS_THRESHOLD_CERTIFICATE.md` and `evidence/phase2b/threshold_analysis.json`.

## Finite worlds and reconstruction limits

The implementation is a deterministic three-state, two-action Moore machine: outputs attach to states, including the reset state. The family contains 5,832 **labeled** tables with reset state zero; this is not a count modulo state relabeling. The historical API alias is retained for reproducibility. Distance v1 preserves the old all-permutations-plus-reset-penalty behavior; rooted v2 minimizes over permutations fixing reset and divides output/transition mismatches by nine.

The historical pair expands from `2/10` to `3/10` under v1. Under rooted v2, the same pair changes from `4/9` to `3/9`, so that old expansion does not transfer. A new exact rooted-v2 witness expands from `1/9` to `2/9`. The search exhaustively enumerates and groups all 5,832 candidates but stops at the first verified witness; it does not rank every witness or prove no others exist. Its log counts reset observations, output symbols, transitions, candidate scans, trace simulations, prediction work, and table-entry comparisons explicitly.

The separate exhaustive family calculation reports:

| Observation budget | Transcript classes | Maximum class diameter | Worst-case minimax radius | Classes identified up to rooted isomorphism |
|---|---:|---:|---:|---:|
| one reset | 2 | `8/9` | `7/9` | 0 |
| reset, `[0]`, `[1]` | 8 | `8/9` | `7/9` | 0 |
| all strings through length 2 | 116 | `8/9` | `6/9` | 4 |
| all strings through length 4 | 1,054 | `8/9` | `6/9` | 1,028 |

Even the length-four budget does not recover every target up to rooted isomorphism. The fixed lexicographic selector's worst error remains `8/9`. These are exact limits for the declared finite family, query sets, and metric—not estimates for arbitrary systems.

For fixed deterministic `O_B`, a hypothesis family `H`, and a deterministic consistent selector `s`, `C_B(U)=s(O_B(U))` preserves observations, so `O_B(C_B(U))=O_B(U)` and `C_B(C_B(U))=C_B(U)`. Fixed points are exactly selector representatives, one per attainable transcript. Idempotence is not fidelity. For indistinguishable `U,V`, the triangle inequality gives `max(D(U,C_B(U)),D(V,C_B(V))) >= D(U,V)/2` under the stated metric or pseudometric assumptions. A randomized estimator obeys the corresponding expected lower bound when its shared random tape is independent of the target and estimates lie in the metric space. See `docs/RECONSTRUCTION_OBSTRUCTION_THEOREM.md` and `docs/FORMAL_PROOF_LEDGER.md`.

## Self-model observer

The new observer predicts its FIFO memory/eviction and posterior candidate count; those predictions affect its next query choice and receive an independent replay score. The development run uses one target, six queries, a three-query memory, and an 18-transition cap, with self-model, ordinary active-identification ablation, sham, and a privileged oracle upper bound. It is classified `DEVELOPMENT_FEASIBILITY_ONLY`. The forecast changes acquisition order, but total computation is not matched, and one target cannot establish benefit. No confirmatory score was run. Protocol v0.2 is not preregistered or frozen; counterbalanced self/peer probes, bias correction, null/power planning, matched computation and information budgets, and separated confirmatory data remain acceptance gates. The oracle is not comparable to observational arms.

`evidence/phase2b/research_execution_receipt.json` links the World A specification, observer and protocol bytes, acquisition histories, budgets, candidates, scores, test receipts, and evidence digests. It is unsigned. The target hash is an integrity digest, not a secrecy commitment or authenticated provenance.

## Lean record

The pinned Lean 4.35.0 / Mathlib v4.35.0 build checks 21 declarations: three core declarations and 18 Mathlib declarations. The Mathlib additions cover endpoint signs, equilibrium elimination, quadratic-root uniqueness under explicit sign hypotheses, the scalar Schur identity, fast-block principal-minor inequalities, reconstruction observation preservation and idempotence, a pseudometric error lower bound, and eight boundary-face inequalities. The exact statements and assumptions are listed in `docs/FORMAL_PROOF_LEDGER.md`; `#print axioms` output is in `receipts/phase2b_lean_build_2026-11-30.txt`.

No custom axioms, `sorry`, `admit`, or `native_decide` remain in source. The real-number results use Lean's standard `propext`, `Classical.choice`, and `Quot.sound` dependencies; the generic reconstruction identities report no axioms. The formalization does not prove the M-matrix theorem, physical-root existence, ODE invariance/convergence, or the bifurcation theorem itself. A failed first Phase II-B proof attempt is separately summarized and marked superseded in `receipts/phase2b_lean_failed_attempt_2026-11-30.txt`.

## Reproduction, tests, and manifests

The current inventory is 5 foundation tests, 15 Phase II tests, and 25 Phase II-B tests; dynamic discovery confirms 5 and 40 respectively. On Windows ARM64 (Python 3.12.10) and WSL2 ARM64/aarch64 (Python 3.14.4), the foundation suite (5) and research suite (40) passed in normal, `-O`, and `-OO` modes. Each platform therefore records six successful runs, with 135 test executions per platform. Inventory and Lean-source placeholder checks also pass on both platforms. Exact rational checks cover nine parameter-grid cases in addition to the nominal case; the full research harness regenerated its results and four plots into a fresh Phase II-B evidence directory.

The complete repository manifest lists every public repository file except the manifest file itself; it includes the payload manifest. The layered Phase II payload manifest excludes itself and the inherited foundation files to avoid circularity. Both manifests were regenerated and checked after the final evidence edits. Actions run 46438915421 passed on publication commit 1bb06ccd24b99a45399ae2ad8b94d25322b89634. This documentation-and-manifest follow-up requires a fresh exact-head run before merge.

## Ecosystem and integration

The audit covers 20 repositories: 17 public external repositories, the target repository, and two private repositories. Public commit snapshots, relevant files, methods, evidence boundaries, rights, and dispositions are in `docs/ECOSYSTEM_AUDIT_PHASE2B.md`. Private names and paths remain in an excluded local audit record. No external repository was modified and no private source was copied. Python remains the authoritative implementation. LRSC spectral methods are deferred to structured worlds; SharkByte has no adapter or trace-equivalence result; SharkLang and Evidence Desk remain evaluation-only; Navier–Stokes and Riemann projects are method references; Physics and Bounded Existence are mathematical predecessors, not equivalent systems. The complete disposition is in `docs/ECOSYSTEM_INTEGRATION.md`.

## Publication gates and open questions

The existing PR and its history are retained. Manuscript publication clearance and visual review are complete, and both manifests have been regenerated and independently checked. Exact-head CI passed on publication commit 1bb06ccd24b99a45399ae2ad8b94d25322b89634; the current documentation-and-manifest follow-up must pass its own exact-head run before merge. PR #1 is ready for review, has no review submissions yet, and remains unmerged. A green workflow is computational verification, not proof of the mathematical analysis. Public materials include the three author-authorized manuscript originals and the separately labeled cosmology display derivative, sanitized historical transcriptions, and research receipts. Unredacted execution transcripts and unrelated private research remain excluded.

Open questions include the global basin boundary and persistence above threshold; whether the Schur/Perron sufficiency assumptions can be weakened; exact identifiability under richer adaptive query budgets; whether self-modeling adds value under matched computation and information budgets across multiple targets; and whether a later structured spectral-world study can pass both predictive and causal-reconstruction gates. A SharkByte implementation would require an independent trace-equivalence and resource-accounting result before any integration claim.