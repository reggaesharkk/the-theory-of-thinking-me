# The Theory of Me

What happens when a system becomes capable of modeling itself and reconstructing the conditions that produced it?

I began exploring this question in September 2026 through three foundational manuscripts: A Recursive Information–Consciousness Cosmology, Operationalizing Self-Modeling Organization, and Information Becomes the Observer — Book IV.

What began as a theoretical question has since developed into a mathematical and computational research programme involving nonlinear dynamics, exact arithmetic, formal verification, self-modeling and the limits of recursive reconstruction.

I am interested not only in what a system can reconstruct, but also in what it fundamentally cannot recover.

The Theory of Me is where I bring these questions together.

## My flagship preprint

**The Theory of Me: Mathematical Foundations of Self-Modeling, Emergence and Recursive Reconstruction**  
Version 0.1 · Preprint · Published 1 December 2026 · Not peer reviewed

I have published the preprint under its registered version-specific DOI: [10.5281/zenodo.24688720](https://doi.org/10.5281/zenodo.24688720). It resolves to the [Zenodo record](https://zenodo.org/records/24688720). The existing [GitHub v0.1.0 release](https://github.com/reggaesharkk/the-theory-of-thinking-me/releases/tag/v0.1.0) carries the same version.

- [Read the manuscript PDF](manuscript/v0.1/The_Theory_of_Me_v0.1.pdf)
- [Get the LaTeX source](manuscript/v0.1/The_Theory_of_Me_v0.1_LaTeX_Source.zip)
- [Get the reproducibility archive](manuscript/v0.1/The_Theory_of_Me_v0.1_Reproducibility.zip)
- [View the registered citation](CITATION.cff)
- [Read the Zenodo publication receipt](docs/ZENODO_PUBLICATION_RECEIPT.md)

## Questions I investigate

I study how a system can represent its own state and process, when that representation improves information acquisition, and what an observer can infer about a system from finite interactions. I connect those questions to nonlinear dynamics and recursive reconstruction while keeping mathematical models distinct from claims about physical systems.

My programme combines four strands:

1. Dynamical models of reconstruction capacity, self-modeling organization, information and technological feedback.
2. Operational measurements of self-modeling, with explicit controls and falsification conditions.
3. Finite artificial worlds where transition laws and observation budgets can be exhaustively analyzed.
4. Resource-constrained reconstruction, causal identifiability and recursive fidelity.

## Results I have established

### Nonlinear dynamics and emergence

For the specified cooperative three-state model, I prove existence of a unique globally asymptotically stable equilibrium under constant positive technological input. I also prove convergence to the corresponding equilibrium when bounded input converges to a positive constant.

I extend the model with endogenous technological feedback:

    R' = a Γ T (1 − R) − bR
    Ψ' = cR (1 − Ψ) − dΨ
    Γ' = eΨ + fT − gΓ
    T' = αRΨ (1 − T/Tmax) − βT + u

For the nominal rational parameter set, with β = 7/20 and k = α/β, exact interval arithmetic isolates the critical point and certifies a nondegenerate saddle-node:

- Tcrit lies in [0.2290853819477, 0.2290853819478].
- kcrit lies in [1.34048154236, 1.34048154237].
- At β = 0.35, alphacrit lies in [0.469168539826, 0.4691685398295].

An analytic Schur-complement and Perron argument classifies the full Jacobian at interior positive equilibria. The sign of the reduced scalar determines local stability: the negative-sign branch is Hurwitz, the positive-sign branch has a positive real eigenvalue, and the fold has a simple dominant zero eigenvalue with the remaining modes strictly stable. Exact rational enclosures certify the fold curvature, parameter transversality and nonzero reduced quadratic coefficient.

I give the complete assumptions and derivations in the [bifurcation and stability audit](docs/BIFURCATION_AND_STABILITY_AUDIT.md), the [endogenous threshold certificate](proofs/ENDOGENOUS_THRESHOLD_CERTIFICATE.md), the [constant-input theorems](docs/CONSTANT_INPUT_THEOREMS.md), and the [variable-input proofs](proofs/VARIABLE_INPUT_PROOFS.md).

### Finite reconstruction and its limits

I model an artificial world as a deterministic three-state, two-action Moore machine. Each state carries a binary output, including reset state 0. The finite family contains 5,832 labeled transition tables. This count is over labeled tables, not isomorphism classes.

I keep two distances separate. Historical v1 includes all state permutations and a reset penalty, with denominator 10. Rooted v2 permits only relabelings that fix reset and uses denominator 9. The historical witness remains 2/10 → 3/10 under v1; under rooted v2 the same pair is 4/9 → 3/9. I also preserve a separate rooted-v2 counterexample, 1/9 → 2/9.

Exhaustive enumeration gives these observation limits:

| Query budget | Transcript classes | Maximum class diameter | Worst minimax radius | Identifiable up to rooted isomorphism |
| --- | ---: | ---: | ---: | ---: |
| Reset only | 2 | 8/9 | 7/9 | 0 |
| Reset, [0] and [1] | 8 | 8/9 | 7/9 | 0 |
| All strings through length 2 | 116 | 8/9 | 6/9 | 4 |
| All strings through length 4 | 1,054 | 8/9 | 6/9 | 1,028 |

Even with all reset strings through length four, the observation budget does not identify every target up to rooted isomorphism. A fixed lexicographic consistent selector has worst error 8/9 in this family. The exact minimax radius is 6/9.

For a fixed deterministic observation map and consistent selector, reconstruction preserves observations and is idempotent. Idempotence does not imply faithful recovery. If two targets are observationally indistinguishable, their distance gives a lower bound on the worst reconstruction error: at least half their separation under the stated metric or pseudometric assumptions. I state the result and assumptions in the [reconstruction obstruction theorem](docs/RECONSTRUCTION_OBSTRUCTION_THEOREM.md).

The machine results concern reconstruction of an artificial-world transition law. They do not model physical causal reproduction.

### Self-modeling measurements

My original Ψ measurement proposal sets out definitions, matched-control requirements and falsification conditions. I trace every requirement against the current observer in the [Ψ requirements matrix](docs/PSI_REQUIREMENTS_TRACEABILITY.md).

The current observer predicts its FIFO-memory update and posterior candidate count, then uses those forecasts when selecting its next query. The one-target development run uses six queries, a three-query memory and an 18-transition cap. Its computation is not matched to the ordinary active baseline, and it is not a confirmatory experiment. Predicting its own memory state alone does not satisfy the original Ψ proposal.

I preserve the ongoing DesignLab confirmatory experiment unchanged. The current prototype is feasibility evidence only; the prospective follow-up remains described in the [Phase III research specification](docs/PHASE_III_RESEARCH_SPECIFICATION.md).

### Formal and computational evidence

My pinned Lean 4.35.0 and Mathlib v4.35.0 development checks 21 declarations: three core declarations and 18 Mathlib declarations. These cover algebraic identities, reconstruction properties, a metric lower bound and model-specific boundary inequalities. The Lean project does not formalize the continuous-time ODE stability or bifurcation theorems. The exact assumptions and axiom dependencies are in the [formal proof ledger](docs/FORMAL_PROOF_LEDGER.md).

The Phase II-B evidence includes exact rational checks over the nominal system and nine additional parameter-grid cases, finite-family enumeration, counterexample searches, machine-readable results and execution receipts. Previous cross-platform runs passed on Windows ARM64 and Ubuntu WSL2 ARM64 in normal, optimized and stripped-docstring Python modes. Their environment details and test counts are recorded in the dated receipts and [Phase II-B final audit](docs/PHASE_II_B_FINAL_AUDIT.md).

- [Constant-input trajectories](evidence/phase2b/full_run/plots/constant_input_trajectories.svg)
- [Endogenous equilibrium branches](evidence/phase2b/full_run/plots/endogenous_equilibrium_branches.svg)
- [Reconstruction error by observation budget](evidence/phase2b/full_run/plots/reconstruction_error_by_budget.svg)
- [Recursive generation fidelity](evidence/phase2b/full_run/plots/recursive_generation_fidelity.svg)
- [Phase II-B results](evidence/phase2b/full_run/results.json)
- [Finite-family bounds](evidence/phase2b/finite_family_bounds.json)
- [Self-model development run](evidence/phase2b/self_model_development.json)
- [Exact rooted-v2 counterexample](evidence/phase2b/operator_counterexample_v2.json)
- [Research execution receipt](evidence/phase2b/research_execution_receipt.json)

## Foundational manuscripts and research chronology

I began developing this line of research in September 2026. The three foundational manuscripts are available in their original bytes:

- [A Recursive Information–Consciousness Cosmology](original/A_Recursive_Information_Consciousness_Cosmology.pdf)
- [Operationalizing Self-Modeling Organization](original/Operationalizing_Self_Modeling_Organization.pdf)
- [Information Becomes the Observer — Book IV v0.1](original/Information_Becomes_the_Observer_Book_IV_v0_1.pdf)

The supplied PDF metadata dates are 10 September 2026 for the first two manuscripts and 19 September 2026 for Book IV. I treat those as metadata dates, not independently authenticated publication dates. A separately labeled [display derivative](renderings/A_Recursive_Information_Consciousness_Cosmology_display_derivative.pdf) documents two rendering repairs to the cosmology PDF; the original remains unchanged and authoritative. I reviewed every page, equation, figure and table. The review and source record are in [Foundational manuscript integration](docs/FOUNDATIONAL_MANUSCRIPTS.md) and [original-source provenance](docs/ORIGINAL_SOURCE_PROVENANCE.md).

My research sequence is:

1. The foundational cosmology manuscript develops a speculative information, self-modeling and closure framework.
2. The Ψ proposal isolates an operational behavioral measurement, its controls and falsification conditions.
3. Book IV connects Ψ, DesignLab, information-theoretic physics and recursive cosmology while separating their evidence levels.
4. Phase I translates selected claims into dynamical equations with explicit assumptions.
5. Phase II preserves and replays the historical Windows and Ubuntu scripts, then develops continuous-time analysis and finite-world reconstruction.
6. Phase II-B adds the full-Jacobian stability classification, exact fold certificate, corrected Moore-machine semantics and exhaustive observation-class bounds.
7. Phase III specifies prospective tests of self-modeling, information acquisition and retention, causal identifiability, resource-constrained reconstruction and recursive fidelity. I have not executed or preregistered that specification.

I maintain the full dated sequence in [Research Chronology](docs/RESEARCH_CHRONOLOGY.md) and the original works’ requirement-by-requirement connections in the [Book IV research crosswalk](docs/BOOK_IV_RESEARCH_CROSSWALK.md).

## Reproduce my results

From the repository root, use Python 3.12 and install the pinned CI dependencies:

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

For Lean 4.35.0, run these commands from lean/:

    lake build TheoryOfMe
    lake build TheoryOfMeMathlib
    lake env lean TheoryOfMe.lean
    lake env lean TheoryOfMeMathlib.lean

The CI workflow runs the Python research checks and both Lean targets on Ubuntu x86-64. The recorded local and WSL2 runs use ARM64 environments and remain separately identified from CI. The test inventory gate requires 5 foundation tests, 15 Phase II tests and at least 15 Phase II-B tests; dynamic discovery verifies 5 foundation and 40 research tests. I retain the exact platform receipts under receipts/.

## Evidence boundaries and open questions

I distinguish analytic proofs, rational interval certificates, Lean-checked statements, finite exhaustive computation, numerical diagnostics and development-stage experiments throughout the repository. A green CI run verifies the configured computation; it does not establish a scientific interpretation by itself.

My finite reconstruction results apply to the declared Moore-machine family and observation budgets. They do not establish physical causal reproduction or the generation of a physical universe. My self-model observer has not met the original proposal’s matched-control requirements and has no confirmatory result. The Lean code checks supporting algebra, not the continuous-time ODE theorems. The preprint has not undergone external peer review. None of these results demonstrates consciousness or cosmological closure.

Questions I leave open include the basin boundary and global persistence above the nominal fold, broader Schur/Perron conditions, identifiability under richer adaptive query budgets, and whether self-modeling adds value under matched information and computation across multiple targets. My Phase III specification also requires explicit resource accounting; abstract computation budgets are not measured physical energy or thermodynamic entropy.

## Copyright and rights

I retain **All Rights Reserved**. Copyright © 2026 Prince Upadhyay. Publication of these manuscripts and the flagship preprint grants no open-source or Creative Commons license. Existing third-party licenses and earlier express grants retain their original scope.

I preserve the three original manuscript PDFs byte-for-byte. The four raw execution scripts and transcripts remain private; the repository contains only clearly labeled sanitized historical transcriptions. The complete SHA-256 manifest covers the public repository files, and the Phase II payload manifest is maintained separately.
