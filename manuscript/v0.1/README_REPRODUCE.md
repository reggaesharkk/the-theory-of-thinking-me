# The Theory of Me v0.1

**Preprint; not peer reviewed.** Version-specific DOI reserved: 10.5281/zenodo.24688720. The Zenodo draft is not yet publicly published.

## Flagship manuscript

- [PDF](The_Theory_of_Me_v0.1.pdf)
- [Editable LaTeX source](The_Theory_of_Me_v0.1_LaTeX_Source.zip)
- [Reproducibility archive](The_Theory_of_Me_v0.1_Reproducibility.zip)
- [Zenodo metadata and reserved DOI](ZENODO_METADATA.md)
- [CITATION.cff](CITATION.cff)

The analysis and evidence are pinned to Phase II-B source revision fa89376e39182a696d4b39f1c6fdf218fa17e499. The DOI is reserved for Zenodo draft 24688720, not yet registered through public release.

## Reproduction

Use Python 3.12.10 for the recorded Windows run and Python 3.14.4 for the historical WSL2 run. Install the baseline dependencies from requirements-ci.txt. From the repository root, the recorded verification commands are listed in docs/REPRODUCING_RESULTS.md.

For the manuscript, use Tectonic 0.17.0 and run: tectonic --untrusted --keep-logs --outdir build manuscript.tex

For the included supplementary replay, install requirements-candidate.txt and run: python replay.py. This replay does not replace the full rational interval fold certificate. It reproduces the stationary polynomial and finite-family results.

The repository contains exact certificates, proofs, figure sources, machine-readable results, tests and Lean formalization. The Lean project verifies supporting algebraic statements, not the continuous-time ODE and bifurcation proofs. Read MANUSCRIPT_REVIEW_REPORT.md and CLAIM_BOUNDARIES.md for evidence scope and limitations.

Rights: Copyright © 2026 Prince Upadhyay. All Rights Reserved. Public access does not grant an open-source or Creative Commons license.
