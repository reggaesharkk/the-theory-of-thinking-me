# Recursive reconstruction protocol v0.2 — development specification

**Status: DEVELOPMENT ONLY; NOT PREREGISTERED.** This document records the corrected finite-machine semantics and gates for a future confirmatory study. The Phase II-B observer result is one-target feasibility evidence on World A. It must not be included in confirmatory scoring. The earlier frozen text remains unchanged in docs/RECURSIVE_CLOSURE_PROTOCOL.md and its original digest remains in evidence/protocol_sha256.txt.

## Corrected target and reconstruction definitions

The finite target family is every labeled three-state, two-action deterministic Moore table with binary state outputs and reset state 0. The output is attached to the current state; the reset observation is the output of state 0. There are \(3^6 2^3=5{,}832\) labeled tables. This is not a count of isomorphism classes. State renaming is handled only by the explicitly defined rooted v2 pseudometric.

For a reset-query set B, O_B(U) contains the complete output trace for each query, including one reset output per query. A deterministic selector s chooses a consistent hypothesis and C_B(U)=s(O_B(U)). Consistency yields observation preservation and idempotence. It does not establish hidden-table fidelity. The v1 and corrected rooted v2 distances, historical replay, and exhaustive v2 witness are specified in docs/RECONSTRUCTION_OPERATOR.md.

## Development observer and arms

The development observer has a FIFO query memory with capacity 3. At each acquisition step it forecasts the buffer update and the surviving candidate family for each possible query outcome. It uses the forecasted memory-conditioned information score in query selection. This changes acquisition order relative to the active-identification ablation on the single World A replay. The score for predicting the observer's own buffer/count process is logged and independently replay-audited separately from held-out world prediction and rooted table error.

The development replay includes:

- **Self-model arm:** forecasts its memory update and candidate count; uses the forecast in query choice.
- **Active baseline:** selects by ordinary information gain without using the forecast.
- **Sham:** computes forecasts but permutes which candidate query receives a forecast score; it retains similar forecast computation while breaking the intended query link.
- **Oracle upper bound:** uses hidden target outputs to rank candidate queries. Every privileged target lookup and output symbol is counted, and this arm is excluded from observational comparisons.

Each arm is capped at six queries and 18 action transitions on this development replay. Reset probes, output symbols, candidate scans, trace simulations, symbol and transition predictions, self-model probes, buffer writes and evictions, held-out prediction calls, and oracle disclosures are recorded. The three observational arms have the same query/transition caps; their total computation differs because the self-model forecast adds work. This replay is therefore not a matched-computation study.

## Gates before confirmatory work

No confirmatory target or split may be generated or scored until all of the following are approved in a new protocol version and frozen by a recorded SHA-256 digest:

1. A multi-target sampling frame and exclusions, with a power analysis based on development data that are kept out of confirmatory scoring.
2. Preregistered target-level randomization, primary endpoint, estimator, missing-data rules, stopping rule, and statistical analysis.
3. A computation budget matched across self-model, active baseline, and sham arms, or a preregistered equal-resource frontier comparison. Report queries, reset outputs, output symbols, action transitions, all candidate evaluations and trace operations, and internal prediction work.
4. A locked self-model implementation whose forecast causally changes acquisition. The sham must break that link while preserving the forecast computation. Ablation must remove the self-model input while preserving the active selector.
5. Independent audit code that recomputes internal self-process scores and every cost counter from recorded logs without access to observer internals.
6. Separate held-out world reconstruction, predictive accuracy, table fidelity, and internal self-process outcomes. No metric may be defined from another endpoint.
7. A target-blind dry run on fresh development targets, with all acceptance thresholds declared before execution, plus fixed code/environment hashes.
8. Explicit accounting for any oracle or privileged information. Such arms remain upper bounds and cannot be mixed into the primary comparison.
9. A rerun of the protocol and test gates under ordinary Python, -O, and -OO, so no safety check depends on language assertions.

The current one-target data are insufficient to estimate effect size, variance, power, or population performance. The previously proposed seeds, cohort sizes, permutation test, and held-out sequences in v0.1 remain historical suggestions only: they are not imported as a preregistered Phase II-B design because v0.1 used incorrect Mealy terminology and a different reset-distance definition.

## Evidence status and interpretation

The evidence file evidence/phase2b/self_model_development.json is tagged DEVELOPMENT_FEASIBILITY_ONLY. It shows that a bounded software process can predict its own FIFO memory update and candidate count and route that forecast into acquisition. It does not establish a general improvement over active identification, validated metacognition, consciousness, or reconstruction of a physical system.

The frozen v0.1 protocol has not been executed. Its checksum preserves that historical specification, not a result. A later confirmatory protocol must have a new version and digest.

