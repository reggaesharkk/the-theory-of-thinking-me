# Sanitized historical transcriptions

These four UTF-8 files are derived transcriptions of the four historical code/transcript sources. The private originals remain byte-preserved and are not included here. These public files are **not byte-identical** to those originals. Local account, prompt, and host identifiers have been removed or generalized. No new license grant is made.

| Public transcription | Original-source hash alias | SHA-256 of private original | Sanitization and evidence limit |
| --- | --- | --- | --- |
| `ubuntu_setup_and_script.txt` | `ubuntu_setup_and_script` | `f0ae0583fc7ffd6d499e38d85acbd454a8a3f947defb2bc19ce2b0fa6b638cf1` | Host-identifying platform detail removed. The original uses `assert`, which Python strips under `-O` and `-OO`. |
| `ubuntu_execution_transcript.txt` | `ubuntu_execution_transcript` | `a6945aebdeaa02de97cc8f00c7711221ecf267b728ec754b7731bd74825b865a` | Shell user/host prompt and detailed kernel build string redacted; calculation output retained. Its claim of bit-for-bit agreement is not established by rounded output. |
| `powershell_math_script.txt` | `powershell_math_script` | `6ae25f4f288445f0cdb307f0a6bb7fbef92fd04b35e2c4354d654b0c93370423` | No local account or device identifier was present in the script; a provenance and warning header was added. It prints PASS/FAIL but does not make every failed condition a nonzero process exit. |
| `powershell_5_1_transcript.txt` | `powershell_5_1_transcript` | `ebb1179315dbfb8d0e1923254584e7bf1f596540502d7b9d25cf543ea5963430` | Local PowerShell prompt path redacted; the recorded numerical table and messages are retained. |

The foundational manuscript PDF is not included: the review found missing mathematical glyphs in its rendered pages and no explicit redistribution notice. See `docs/PDF_PUBLICATION_DECISION.md`.

`evidence/source_hashes.json` identifies the original bytes by neutral aliases, size, and SHA-256. `receipts/source_hash_verification_2026-11-29.txt` records the earlier independent hashing; the Phase II-B recheck is `receipts/source_hash_verification_2026-11-30.txt`. Integrity checks, replay outcomes, mathematical verification, and authorization are separate claims; these transcriptions do not turn historical output into a proof.
