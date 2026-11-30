# Phase II-B self-model development audit

## Implemented mechanism

The module artificial_world/self_model.py contains a development-only observer with a FIFO query buffer and bounded query, action-transition, and candidate-family limits. At each step it forecasts buffer eviction, retained observations, and the candidate count after each possible acquisition outcome. It uses the forecasted memory-conditioned information score in query selection, so the internal model can alter acquisition rather than merely describe the system after the fact.

The replay has three observational arms: forecast-guided self-model, active-information ablation, and forecast-computation sham. A separate oracle upper bound selects with privileged target outputs. Independent auditor code reconstructs the buffer and candidate counts from each logged observation without reading the observer's internal buffer.

## Current evidence

The experiment runs one fixed target, World A, for six queries. The self-model arm selects a different acquisition sequence than the active ablation, satisfying a causal-relevance feasibility check. All reported world and internal costs are explicit in evidence/phase2b/self_model_development.json. The self-process score concerns predicted buffer eviction, retained query set, and candidate count; world prediction and rooted table error are separate fields.

## Limits and next gate

This is a software observer in a finite deterministic benchmark. Exact replay agreement on one target verifies implementation consistency; it does not establish generalization, benefit, cognitive metacognition, or consciousness. The forecast currently adds compute beyond the active baseline, and the target sample is one. No confirmatory study has run. Before a confirmatory split, freeze a new protocol with a multi-target sampling plan, independent audit, a causal sham, a power analysis, and matched-computation or equal-resource comparisons.

