# The Theory of Me

**A mathematical research program on self-modeling, information, and recursive reconstruction.**

Prince Upadhyay · Independent research · [Research portfolio](https://github.com/reggaesharkk/Reggae-shark-universe-) · [ORCID](https://orcid.org/0009-0002-1170-4487)

> Can a system acquire enough information about itself to reconstruct the conditions that generated it?

This project returns to the foundational manuscript *A Recursive Information–Consciousness Cosmology* and separates its testable mathematics from its speculative physical interpretation. It is an independent research program, not a claim to have established a new cosmology or demonstrated consciousness.

## The originating idea

```mermaid
flowchart LR
    U["U · System with observers"] --> P["Ψ · Self-modeling"]
    P --> G["Γ · Self-relevant information"]
    G --> R["R · Reconstruction capacity"]
    R --> C["C(U) · Successor system"]
    C -. "Hypothesized closure" .-> U
```

The manuscript proposes a closure condition `C(U*)=U*` and a distance-based proximity `Π=1−D(U,C(U))`. Its numerical experiment instead reports the distinct product proxy `RΨ`. Neither is evidence of physical or cosmological closure.

## Research ledger

| Result | Status |
| --- | --- |
| Original PowerShell and Ubuntu outputs | Historical record independently replayed; rounding reproduced; “bit-for-bit” claim not established by historical output |
| Constant positive input | Forward invariance, information bounds, unique equilibrium, global attraction, and local exponential stability proved analytically |
| Bounded time-varying input | Order comparison, finite-time perturbation bound, and convergence for asymptotically constant input proved under stated assumptions |
| Endogenous technology feedback | New candidate extension; one fixed coefficient set has an exact rational threshold enclosure; branch spectra are numerical |
| Lean formalization | Seven exact/algebraic declarations checked with Lean core and Mathlib; no ODE theorem is kernel-checked |
| Artificial world | Bounded finite Mealy environment and non-self-modeling observer implemented; one-target results are exploratory |
| Recursive closure | Concrete operator and fixed distance defined; a distance-expansion counterexample is preserved |
| Self-modeling benefit | Open; prospective protocol frozen but the confirmatory observer/control study has not run |
| Physical closure and cosmological prediction | Open; not established by the ODE or finite-state benchmark |

## Reproduce

With Python 3.10+:

```sh
python experiments/replay_historical.py
python -O experiments/replay_historical.py
python -OO experiments/replay_historical.py
python experiments/exact_checks.py
python experiments/threshold_analysis.py
python experiments/run_research.py
python experiments/check_reconstruction_counterexample.py
python -m unittest discover -s tests -v
python -O -m unittest discover -s tests -v
python -OO -m unittest discover -s tests -v
```

The core ODE code uses only the standard library. Exact threshold analysis and numerical spectra use SymPy and NumPy. Windows ARM64 and WSL2 ARM64 results are stored separately under `evidence/`; `python experiments/compare_platform_runs.py` compares the runs and validates all generated SVG files. See [reproduction instructions](docs/REPRODUCING_RESULTS.md), [environment](ENVIRONMENT.json), and [execution receipts](receipts/README.md).

## Research tree

- `original/`: exact local copies of the five supplied sources. Raw attachments are excluded from public commits because no redistribution license was supplied and the transcripts contain device-local identifiers.
- `proofs/`: analytic derivations and exact threshold certificate.
- `lean/`: pinned Lean 4/Mathlib project and declaration-level ledger.
- `src/`: constant/time-varying ODE and endogenous model implementations.
- `experiments/`: historical replay, exact checks, threshold, cross-platform comparison, and scenario harness.
- `artificial_world/`: finite machine world, bounded observer, and reconstruction tools.
- `tests/`: regression suite that remains active under Python optimization flags.
- `evidence/` and `receipts/`: machine-readable results, plots, hashes, and execution records.
- `MANIFEST_SHA256.txt`: hashes of the derived Phase II payload; the five raw source copies remain local and are omitted from the public branch.
- `docs/`: hostile audit, theorem statements, prospective protocol, literature note, and claim boundaries.

## Related research

[Ψ Self-Modeling Benchmark](https://github.com/reggaesharkk/psi-self-modeling-benchmark) · [Self-Referential Processing DesignLab](https://github.com/reggaesharkk/self-referential-processing-designlab) · [Dynamical Sector](https://github.com/reggaesharkk/physics-v1-dynamical-sector) · [Bounded Existence](https://github.com/reggaesharkk/theory-of-bounded-existence) · [IntentSeal](https://github.com/reggaesharkk/intentseal)

These are possible future collaborators, not dependencies or evidence that the cosmological hypothesis is true. No other repository was modified.

## Research principles and rights

Make definitions explicit. Prove what follows. Preserve failed tests. Do not treat numerical agreement as a theorem or a mathematical fixed point as evidence of physical universe generation. No new DOI, peer-review status, or external use is claimed.

New material in this repository is reserved unless explicitly licensed otherwise; existing third-party and earlier express licenses are unaffected. This branch adds no new license grant.
