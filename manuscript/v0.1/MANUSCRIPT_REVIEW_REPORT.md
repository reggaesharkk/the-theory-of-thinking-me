# Manuscript review report — The Theory of Me v0.1

The full mathematical review and earlier 13-page visual review are preserved from the prior gate report; they were not rerun. The final DOI-bound PDF was rebuilt with Tectonic 0.17.0 using the D: cache. All 13 pages were rendered at 120 DPI and visually inspected; pages 1 and 13 were also inspected at full resolution. The title page, reserved DOI, rights statement, closing DOI note, pagination, and repeated preprint/non-peer-reviewed footer render cleanly, with no clipping, overlap, or missing-glyph defects.

An exact line-by-line comparison against the reviewed candidate source found only publication-metadata/status edits: PDF metadata; the `\doi` macro; title/status wording; the status and rights paragraph; and the final DOI registration note. Restoring those strings and removing the `\doi` macro reproduces the reviewed source line-for-line. No equation, theorem, proof, numerical statement, or historical claim changed. Final PDF SHA-256: `84a17c9ed8c4950d4e4e6855043a921d787de9f4603ea09ed188cd19ea7355`.

## Prior verified results retained

- Source PDF, source ZIP and supplied checksum file were independently hashed in PowerShell and Python; originals remain byte-identical prepublication artifacts. Original source ZIP CRC and its seven internal file digests passed.
- Mathematical review found no essential theorem failure under the stated hypotheses. It covered ODE invariance/boundedness, equilibrium elimination/uniqueness/convergence, time-varying input comparisons, Metzler/M-matrix and Perron/Schur arguments, threshold root isolation, and fold nondegeneracy/transversality.
- Exact fold intervals: T in [0.2290853819477, 0.2290853819478], k in [1.34048154236, 1.34048154237], alpha in [0.469168539826, 0.4691685398295]; k'' in [432843/10000, 432844/10000], beta*q in [59/1000, 8/125], and -beta*q*k'' in [-14/5, -5/2]. Nondegeneracy signs are strict; numeric eigenvalues are diagnostics.
- Supplied replay reproduced the stationary polynomial and finite-family rows across 5,832 labeled Moore tables. Observation-consistent deterministic minimax radii remain distinct from the 4/9 randomized lower bound; counterexamples remain preserved.
- Windows ARM64 Python 3.12.10 ran 45 tests in normal, -O and -OO modes (135 executions), all passing. Existing WSL2 ARM64 receipts record the same 135 passes; this pass did not rerun WSL2.
- Lean 4.35.0 built both pinned targets against Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679; all 21 declarations and exact axiom reports were checked. No sorry, admit or custom axiom was found. Lean does not formalize continuous-time ODE or fold proofs.
- Existing exact-head GitHub Actions passed runs 46440998577 and 46440984759 at the prior evidence head. Exact-head status for the DOI-bound commit is reported by PR #1 checks; this content review preserves historical results.

## DOI-bound metadata update

Reserved DOI: 10.5281/zenodo.24688720; existing Zenodo draft ID: 24688720 at https://zenodo.org/uploads/24688720. The DOI is reserved but not publicly registered until the existing draft is published. Version 0.1 is a preprint and has not undergone external peer review. The publication date will be the actual date of public release, not the local build date.

Rights remain All Rights Reserved. No open-source or Creative Commons license is granted. The manuscript does not establish consciousness, a qualifying empirical Ψ result, physical universe generation, physical causal reproduction, cosmological closure, general reconstruction impossibility, or complete Lean formalization of the continuous-time analysis. Artificial-world transition-law reconstruction is not physical causal reproduction. DesignLab's frozen confirmatory protocol was not changed.
