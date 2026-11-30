# Original source provenance ledger

## Phase II source materials

The five original Phase II materials were independently rehashed from their source locations with Windows PowerShell Get-FileHash and Python hashlib. Python also compared each source byte-for-byte with its private archive copy. The results agree; see receipts/source_hash_verification_2026-11-30.txt. The four raw source scripts/transcripts remain private because they contain execution context and local identifiers. Public historical transcriptions are sanitized derivatives, not original bytes.

## Foundational manuscripts added 30 November 2026

The author supplied two additional manuscripts after the Phase II-B branch was established, and then authorized publication of all author-owned foundational manuscripts subject to privacy and third-party review. All three PDFs were checked using Windows PowerShell SHA-256 and Python hashlib; source and repository copies are byte-identical. Their originals are published under original/. Only the cosmology manuscript has a separately labeled display derivative, documented in PDF_PUBLICATION_DECISION.md. No original bytes were modified.

| Source filename | Repository path | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| A_Recursive_Information_Consciousness_Cosmology (3).pdf | original/A_Recursive_Information_Consciousness_Cosmology.pdf | 430089 | 2e90af3d67d54c3b6b6248f2f0db0fc4ca8bb0bf7f6444b0a7ec90952def4601 |
| Operationalizing_Self_Modeling_Organization (1).pdf | original/Operationalizing_Self_Modeling_Organization.pdf | 80601 | d3427f3806c28cb680dd8da239dc9a6540c9b27d77108b193425d7944cfd159b |
| Information_Becomes_the_Observer_Book_IV_v0_1.pdf | original/Information_Becomes_the_Observer_Book_IV_v0_1.pdf | 167465 | 19b87920f380736222b69739a1b0bc41bfe8f39c3be79172101408d4ce3fcca1 |

The metadata timestamp for the cosmology PDF and the operational Ψ PDF is 10 September 2026. Book IV metadata is 19 September 2026. These dates are PDF metadata, not independently authenticated publication dates. The source PDFs have no embedded attachments; the rendered pages and text were reviewed as recorded in FOUNDATIONAL_MANUSCRIPTS.md.

The author reserved all rights in the manuscripts. **All Rights Reserved. Publication does not grant an open-source or Creative Commons license.** This reservation applies to the three manuscript PDFs and does not silently change the license scope of unrelated material.

## Complete source digest ledger

| Source | Bytes | SHA-256 |
| --- | ---: | --- |
| A_Recursive_Information_Consciousness_Cosmology (3).pdf | 430089 | 2e90af3d67d54c3b6b6248f2f0db0fc4ca8bb0bf7f6444b0a7ec90952def4601 |
| mkdir -p scripts receipts && cat source text | 3301 | f0ae0583fc7ffd6d499e38d85acbd454a8a3f947defb2bc19ce2b0fa6b638cf1 |
| Ubuntu WSL2 execution transcript | 4915 | a6945aebdeaa02de97cc8f00c7711221ecf267b728ec754b7731bd74825b865a |
| PowerShell mathematical verification source | 4140 | 6ae25f4f288445f0cdb307f0a6bb7fbef92fd04b35e2c4354d654b0c93370423 |
| Windows PowerShell 5.1 transcript | 6327 | ebb1179315dbfb8d0e1923254584e7bf1f596540502d7b9d25cf543ea5963430 |
| Operationalizing_Self_Modeling_Organization (1).pdf | 80601 | d3427f3806c28cb680dd8da239dc9a6540c9b27d77108b193425d7944cfd159b |
| Information_Becomes_the_Observer_Book_IV_v0_1.pdf | 167465 | 19b87920f380736222b69739a1b0bc41bfe8f39c3be79172101408d4ce3fcca1 |

The hashes establish byte identity for the reviewed files. They do not authenticate authorship, execution provenance, scientific validity, or publication date.

## Historical PowerShell record

Windows PowerShell 5.1, explicit Euler, initial state (0.01,0.01,0.01), dt=0.01, 4000 steps, T=1, a=1.2,b=0.35,c=1,d=0.3,e=0.55,f=0.25,g=0.45.

Terminal state rounded to six decimals: R=0.832932, Ψ=0.735200, Γ=1.454134, product=0.612372. Maximum absolute vector-field residual: 7.70595838250898e-8.

| a | c | R* | Ψ* | Product |
| --- | --- | --- | --- | --- |
| 0.2 | 0.2 | 0.302932 | 0.167949 | 0.050877 |
| 0.2 | 1 | 0.420256 | 0.583472 | 0.245208 |
| 0.2 | 2.5 | 0.466058 | 0.795242 | 0.370629 |
| 1.2 | 0.2 | 0.768769 | 0.338847 | 0.260495 |
| 1.2 | 1 | 0.832932 | 0.735200 | 0.612372 |
| 1.2 | 2.5 | 0.847925 | 0.876023 | 0.742803 |
| 2.5 | 0.2 | 0.877921 | 0.369197 | 0.324125 |
| 2.5 | 1 | 0.913344 | 0.752749 | 0.687519 |
| 2.5 | 2.5 | 0.921212 | 0.884750 | 0.815042 |

Section 6 arithmetic examples are -1+0.6=-0.4 and -0.5+0.6=0.1. These establish signs only; a constant negative derivative does not by itself imply asymptotic convergence of nonnegative H. The original script reports three PASS verdicts, but its first predicate checks terminal bounds and residual, not monotonicity over all steps. The table is historical output, not independent execution evidence.

## Date and claim boundaries

The supplied PDF metadata dates are 10 September 2026 for the first two manuscripts and 19 September 2026 for Book IV. They are not verified discovery or publication dates. Phase II verification and Phase II-B additions are separately dated in their receipts and chronology. The manuscript’s Π = 1 − D(U,C(U)) is a distance-based definition; the numerical script’s RΨ is a distinct proxy. The files are not silently reconciled or relabeled.