# The Theory of Me

**A mathematical research program on self-modeling, information and recursive reconstruction.**

Prince Upadhyay · Independent research · [Research portfolio](https://github.com/reggaesharkk/Reggae-shark-universe-) · [ORCID](https://orcid.org/0009-0002-1170-4487)

> Can a system acquire enough information about itself to reconstruct the conditions that generated it?

This project returns to my foundational manuscript, *A Recursive Information–Consciousness Cosmology*, and separates its testable mathematics from its speculative physical interpretation. It is an independent research program, not a claim to have established a new cosmology or demonstrated consciousness.

## The originating idea

```mermaid
flowchart LR
    U["U · System with observers"] --> P["Ψ · Self-modeling"]
    P --> G["Γ · Self-relevant information"]
    G --> R["R · Reconstruction capacity"]
    R --> C["C(U) · Successor system"]
    C -. "Hypothesized closure" .-> U
```

The manuscript proposes a closure condition $C(U^*)=U^*$ and a distance-based proximity $\Pi=1-D(U,C(U))$. The first mathematical task is more modest: understand the dynamics of its three-variable toy model.

## Research ledger

| Result | Status |
| --- | --- |
| Original PowerShell equilibrium and sensitivity audit | Recorded numerical evidence; three checks reported PASS |
| Constant positive input: boundedness, uniqueness and global convergence | Analytic proof in the foundation note; independent review pending |
| Parameter sensitivity of the equilibrium | Analytic result in the foundation note |
| Time-dependent input and reconstruction error | Open research |
| Empirical self-modeling | Separate DesignLab and Ψ studies; no consciousness inference |
| Physical closure operator and cosmological prediction | Open; not established by the ODE |

## Reproduce and inspect

- [Mathematical foundation](docs/FOUNDATION.md)
- [Original-source provenance and recorded numerical evidence](docs/PROVENANCE.md)
- [Research roadmap and claim boundaries](docs/ROADMAP.md)
- [Reference implementation](model.py) and [regression tests](test_model.py)

Run with Python 3.10 or newer, using only the standard library:

```sh
python model.py
python -m unittest -v
```

## Related research

[Ψ Self-Modeling Benchmark](https://github.com/reggaesharkk/psi-self-modeling-benchmark) · [Self-Referential Processing DesignLab](https://github.com/reggaesharkk/self-referential-processing-designlab) · [Dynamical Sector](https://github.com/reggaesharkk/physics-v1-dynamical-sector) · [Bounded Existence](https://github.com/reggaesharkk/theory-of-bounded-existence) · [IntentSeal](https://github.com/reggaesharkk/intentseal)

These are related programs, not evidence that the cosmological hypothesis is true.

## Research principle

Make the definitions explicit. Prove what follows. Preserve the failed tests. Do not treat numerical agreement as a theorem or a mathematical fixed point as evidence of physical universe generation.

New material in this repository is reserved unless explicitly licensed otherwise; existing third-party and earlier express licenses are unaffected. No new DOI or peer-review status is claimed.
