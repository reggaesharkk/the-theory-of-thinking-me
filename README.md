# The Theory of Me

**A mathematical research program on self-modeling, information, and recursive reconstruction.**

Prince Upadhyay · Independent research · [Research portfolio](https://github.com/reggaesharkk/Reggae-shark-universe-) · [ORCID](https://orcid.org/0009-0002-1170-4487)

This repository develops testable mathematics motivated by the foundational manuscript *A Recursive Information-Consciousness Cosmology*. It does not establish a physical cosmology or demonstrate consciousness.

## Phase II-B findings

| Area | Finding and evidence boundary |
| --- | --- |
| Endogenous feedback | For the stated rational coefficient set, the positive equilibrium branch has a unique fold with `Tcrit` in `[0.2290853819477, 0.2290853819478]` and `kcrit = alpha/beta` in `[1.34048154236, 1.34048154237]`. Exact rational interval arithmetic certifies a positive second derivative and nonzero reduced fold coefficient. |
| Full-system stability | An analytic Schur-complement/Perron argument proves the fast block Hurwitz at every positive equilibrium and classifies the full Jacobian by the sign of `-beta*q(T)*k'(T)`. The upper branch is locally exponentially stable; the lower branch has a positive dominant real eigenvalue. No exact count of its other unstable eigenvalues is claimed. |
| Global behavior | Extinction is locally exponentially stable for every positive `alpha,beta`. For autonomous zero input and the nominal coefficients, extinction attracts every physical state below threshold. Above threshold, extinction and the upper positive equilibrium are both locally attracting. Basin boundaries and global persistence remain open. |
| Finite reconstruction | The family has 5,832 **labeled** three-state, two-action Moore tables with binary state outputs and reset state 0. Across all reset queries through action length four, exact enumeration finds 1,054 transcript classes, maximum class diameter `8/9`, and worst minimax radius `6/9` in the rooted table pseudometric. This finite family is not fully identifiable, even modulo rooted state isomorphism. |
| Recursive closure | A deterministic consistent selector preserves observations and is idempotent. Neither property entails faithful recovery. The historical v1 expansion `2/10 -> 3/10` is retained; the corrected rooted v2 metric also has a separately found exact witness `1/9 -> 2/9`. |
| Self-model observer | A development prototype predicts its FIFO-memory update and posterior candidate count, then uses that forecast in its next query choice. One-target feasibility evidence is reported separately from world-prediction error. Its computation is not matched to the ordinary active baseline; no confirmatory study has run. |
| Lean | The pinned Lean 4.35.0 project covers algebraic identities, reconstruction idempotence, a metric lower bound, and model-specific boundary inequalities. These are formal algebraic results, not Lean proofs of continuous-time ODE theorems. See the declaration-level ledger. |
| Integrations | The 20-repository research ecosystem was audited. Python remains authoritative; LRSC, SharkByte, SharkLang, and private verification components are not integrated. The reasons and license boundaries are recorded in the ecosystem ledger. |

See the [Phase II-B final audit](docs/PHASE_II_B_FINAL_AUDIT.md) for exact assumptions, verification status, open questions, and historical/new evidence separation.

## Reproduce

Use Python 3.12 and install the pinned CI dependencies:

```sh
python -m pip install -r requirements-ci.txt
python scripts/check_test_inventory.py
python scripts/check_lean_source.py
python -m unittest -v test_model
python -m unittest discover -s tests -v
python -O -m unittest -v test_model
python -O -m unittest discover -s tests -v
python -OO -m unittest -v test_model
python -OO -m unittest discover -s tests -v
python experiments/exact_checks.py
python experiments/threshold_analysis.py
python experiments/check_reconstruction_counterexample.py
python experiments/finite_family_bounds.py
python experiments/self_model_development.py
python experiments/run_research.py
python scripts/manage_manifests.py --check
```

The test inventory gate requires 5 foundation, 15 Phase II, and 15 or more Phase II-B test cases. On Linux x86-64, GitHub Actions also builds both Lean targets and prints declaration axioms. The recorded Windows ARM64 and WSL2 ARM64 runs are separate from that CI environment. A green workflow is computational verification, not a substitute for the analytic proofs or a confirmatory experiment.

For Lean 4.35.0, from `lean/` run:

```sh
lake build TheoryOfMe
lake build TheoryOfMeMathlib
lake env lean TheoryOfMe.lean
lake env lean TheoryOfMeMathlib.lean
```

## Evidence and source handling

- `evidence/phase2b/` contains newly generated Phase II-B machine-readable results; older Phase II records remain separately dated.
- `receipts/` records replay commands, test counts, environments, and formal build output. A receipt establishes the recorded byte digest and execution outcome; it is not a signature or authenticated provenance.
- `original/README.md` explains the source boundary. The five supplied originals remain in the private archive and are omitted from public and Drive deliverables. Sanitized historical replay excerpts are identified as transcriptions, not byte-identical copies.
- `MANIFEST_SHA256.txt` lists SHA-256 digests for all public repository files except that manifest file itself; it includes `PAYLOAD_MANIFEST_SHA256.txt`. The payload manifest excludes itself and seven inherited foundation files to avoid a circular hash. Neither manifest contains private originals.
- `docs/RESEARCH_CHRONOLOGY.md` gives the verified phase order without inventing dates for the original manuscript or project phases.

## Research principles and rights

Definitions and evidence classes are explicit. Numerical agreement is not a theorem. A mathematical fixed point is not evidence of physical universe generation. No new license grant, DOI, peer-review status, or external use is claimed. Existing third-party licenses and earlier express grants retain their original scope.
