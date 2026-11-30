# Original source provenance ledger

> **Phase II-B source-handling update (30 November 2026):** the five original files were independently rehashed from their source locations with Windows PowerShell `Get-FileHash` and Python `hashlib.sha256`. Python also compared each source byte-for-byte with its private archive copy. All five lengths and digests match the ledger; see `receipts/source_hash_verification_2026-11-30.txt`. The raw files remain outside the public repository and Drive package. Four sanitized historical script/transcript transcriptions are under `evidence/historical_sanitized/`; they are explicitly not byte-identical originals. The PDF was not cleared for publication because its rendered pages contain missing mathematical glyphs and no explicit redistribution notice was found; see `PDF_PUBLICATION_DECISION.md`.

All five user-supplied attachments were read in full. Private byte copies are retained in a local archive outside the public repository. The public `original/` directory contains only an explanatory README; the raw files are not committed because transcripts contain machine/account identifiers and no redistribution license was supplied. `evidence/source_hashes.json` records neutral aliases, byte lengths, and SHA-256 digests without local paths.

The source path and its preserved copy were hashed independently with Windows `Get-FileHash -Algorithm SHA256` and Python 3.12.10 `hashlib.sha256`; the hashes and byte lengths agree for every file. See `receipts/source_hash_verification_2026-11-29.txt`. The three existing PDF/PowerShell digests in the baseline repository's `docs/PROVENANCE.md` match; that baseline did not list the two Ubuntu files, which are hashed here. The source bytes were not edited. Derived replays and analysis live outside `original/`.

| Source | Bytes | SHA-256 |
|---|---:|---|
| Manuscript PDF | 430089 | `2e90af3d67d54c3b6b6248f2f0db0fc4ca8bb0bf7f6444b0a7ec90952def4601` |
| Ubuntu setup and Python script transcript | 3301 | `f0ae0583fc7ffd6d499e38d85acbd454a8a3f947defb2bc19ce2b0fa6b638cf1` |
| Ubuntu execution transcript | 4915 | `a6945aebdeaa02de97cc8f00c7711221ecf267b728ec754b7731bd74825b865a` |
| PowerShell mathematical verification script | 4140 | `6ae25f4f288445f0cdb307f0a6bb7fbef92fd04b35e2c4354d654b0c93370423` |
| Windows PowerShell 5.1 transcript | 6327 | `ebb1179315dbfb8d0e1923254584e7bf1f596540502d7b9d25cf543ea5963430` |

## Dates and identifiers

- **Manuscript creation date:** unknown. PDF metadata has a creation timestamp of 2026-09-10 15:10:54 India Standard Time; that is a metadata timestamp, not verified authoring history.
- **Original execution date:** 2026-11-29 is shown in the Ubuntu receipt name and transcript context. The exact Windows execution time is not established by the supplied record.
- **Phase II verification date:** 2026-11-29 (India time). **Phase II-B source-hash recheck:** 2026-11-30 (India time).
- **Public repository publication:** GitHub repository metadata reports creation at 2026-11-29 13:23:10 UTC (18:53:10 India time). The Foundation baseline commit is `e3fa182555c06ddcb9e15bd995e6b4735e34ece7`, committed at 13:27:14 UTC.
- **Archival DOI:** no DOI was found in the inspected repository metadata or focused exact-title search. This search result is not evidence that no DOI exists.

The manuscript's `Π = 1 − D(U,C(U))` is a distance-based definition. The numerical script's `RΨ` is a distinct proxy. The files are not silently reconciled or relabeled.
