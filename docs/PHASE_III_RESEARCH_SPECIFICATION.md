# Phase III prospective research specification

Status: prospective development specification; not preregistered, not executed, and not a report of confirmatory results. This document does not modify the ongoing DesignLab confirmatory experiment, its frozen data, or its analysis. Any future confirmatory work requires a separate protocol version, approval, digest, and data boundary.

## Aim

Build a staged, falsifiable bridge among independent self-modeling measurements, information acquisition and retention, causal identifiability, resource-constrained reconstruction, and recursive fidelity. Each stage has its own estimand and stop rule. Success at one stage does not automatically satisfy the next.

## Core distinctions and terms

- A Ψ-candidate behavioral effect is the paired difference between a self-referential condition and a non-self-referential control whose task, information content, structure, length, and difficulty are matched. It is not consciousness.
- Acquired information is evidence collected from declared queries or inputs. Information gain is conditional on an explicit hypothesis family and prior; the Phase II-B normalized candidate-count reduction is only a finite-family proxy, not general mutual information.
- Retained information is the part of acquired evidence still available to the specified later inference after a declared memory or retention intervention.
- Causal identifiability is uniqueness, or bounded uncertainty, of the target mechanism within a declared model class under a declared observation/intervention set. Predicting observed outputs on a finite holdout is not by itself causal identifiability.
- Reconstruction fidelity is a preregistered distance over target mechanisms or interventions. It must state its equivalence relation, units/normalization, observation set, and whether it is a metric or pseudometric.
- Physical causal reproduction requires a real physical process and an experimentally specified causal criterion. Software representation, simulation, transition-law inference, and finite-machine table reconstruction do not satisfy it.

## Staged questions and gates

### Stage A — Independent self-model measurement

Pre-register paired self-referential and non-self-referential tasks. The self information must be relevant to the response; the control must carry matched length, structure, information content, and difficulty while referring to a peer or other target. Randomize condition order and blind scoring where possible. Register independent task variants before data collection.

Measure the paired response delta and separately score task accuracy, calibration, response bias, and confidence where applicable. Control model size, context length, baseline capability, and general benchmark performance across a multi-system sample. Include a sham and a control whose lack of persistent/accessed self-state is independently verified from architecture. Test whether ordinary pattern completion over immediate input can reproduce the result. A failure of any exclusion or falsification condition in PSI_REQUIREMENTS_TRACEABILITY.md rejects that Ψ-candidate metric.

No self-memory prediction score from the Phase II-B finite observer substitutes for this measurement.

### Stage B — Information acquisition and retention

For every arm and task, record the evidence actually supplied, query/response identity, input and output length, stored state, update/eviction events, and the information available at each later decision. Define acquisition and retention estimands before scoring. Use a prior only when the candidate family and prior are explicit. Keep changes in predictive performance separate from information-theoretic quantities.

Use interventions on retention (for example, controlled access or removal of stored self-related state) only after input content and computation are matched. Preserve negative results and counterexamples.

### Stage C — Causal identifiability

Declare a target class H, observation/intervention operator O_B, transcript classes, and distance D before running reconstruction. Report each equivalence class, its diameter, and a lower bound on any estimator’s worst-case error. For small finite families, use exhaustive enumeration and exact arithmetic; for larger families, state the sampling or relaxation assumptions.

An exact non-identifiability result is informative: it identifies what the current observations cannot distinguish. It does not prove that richer interventions, a stronger prior, adaptive observation, or a different target representation cannot resolve the ambiguity.

### Stage D — Resource-constrained reconstruction

Compare self-model, active baseline, sham, and other controls on a preregistered equal-resource frontier or a vector of matched constraints. Do not hide the self-probe and forecast costs. At minimum, for finite machine experiments report:

B_alg = (queries, resets, action transitions, observed output symbols, candidate tables scanned, candidate trace simulations, predicted symbols/transitions, filter comparisons, memory writes/evictions, stored bytes, held-out scoring calls).

For language-model or black-box systems additionally report model/API calls, input/output tokens, context limits, and any provider-reported compute fields. Mark unavailable quantities as unavailable; do not infer FLOPs from tokens. Do not combine unlike cost dimensions into one scalar unless the conversion weights are fixed and justified before outcome access.

These are abstract computational and experimental counters. They are not measured physical energy, joules, heat, thermodynamic entropy, or entropy production. A physical-energy comparison would require instrumented hardware, calibrated power measurements, device boundaries, and an explicit thermodynamic model. No Landauer conversion is assumed.

### Stage E — Recursive fidelity

Define a fidelity target that can distinguish:
1. representational agreement,
2. simulated transition-law agreement,
3. held-out predictive agreement,
4. agreement under causal interventions, and
5. physical causal reproduction.

Report each level separately. A finite selector fixed point or an idempotent reconstruction operator is not a claim of faithful recovery. No level may be described as the next level without a mechanism and evidence for the transition.

## Exact finite-budget obstruction carried forward

The Phase II-B exhaustive result for 5,832 labeled three-state, two-action Moore tables with reset state 0 uses every reset string through action length four: 31 queries, 98 action transitions, and 129 observed output symbols including reset outputs. It yields 1,054 transcript classes, maximum rooted-v2 class diameter 8/9, and worst exact minimax radius 6/9. Thus, for this specific family, metric, and budget, at least some targets cannot be recovered with zero worst-case error. The two-target theorem gives the general classwise lower bound radius ≥ diameter/2; randomization with target-independent random tape also leaves an expected-error lower bound.

This mathematically constrains the original reconstruction hypothesis only when it is instantiated as reconstruction of this declared target family from this finite observation budget under this rooted table metric. It does not constrain arbitrary physical systems, richer or adaptive experiments, larger budgets, other equivalence relations, or physical universe generation. The historical v1 witness, historical pair under rooted v2, and new rooted-v2 witness remain in the repository and are not discarded.

## Reporting and decision rules

- Freeze hypotheses, estimands, task variants, exclusions, randomized assignments, missing-data handling, stopping, resource accounting, and analysis before confirmatory outcomes are accessed.
- Report null, negative, and counterexample outcomes with the same prominence as positive outcomes.
- A failing Stage A gate stops interpretation as Ψ; it does not imply that all research layers are false.
- A failure of identifiability or fidelity is reported at the specific target/budget/metric level.
- A physical claim requires measured physical implementation and causal tests; simulation results remain software evidence.
- No claim of consciousness, universe production, or cosmological closure follows from a behavioral, statistical, Lean, or finite-machine result.

## Separation from existing DesignLab work

This document is a prospective research specification only. It neither edits nor unlocks the ongoing DesignLab confirmatory experiment. Its data, controls, and endpoints must remain separate unless the experiment’s owner adopts a new protocol through its own controlled process. Existing Phase II-B observer outputs remain development-only and excluded from confirmatory scoring.