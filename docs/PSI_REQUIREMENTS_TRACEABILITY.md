# Operational Ψ proposal: requirements traceability

This matrix compares the complete three-page source proposal with the current Phase II-B observer. The source defines a proposed behavioral construct; it reports no experiment or results. The Phase II-B observer is a development prototype for an artificial finite-world benchmark. It is not an implementation of the source proposal’s Ψ protocol.

## Construct and control requirements

| Original scientific requirement | Proposal location | Phase II-B implementation and evidence | Status and remaining obligation |
| --- | --- | --- | --- |
| Define Ψ as a controlled behavioral difference between self-referential and matched non-self-referential information | Abstract; Sections 1 and 3 | The prototype predicts its own FIFO-memory eviction, retained query set, and posterior candidate count. It does not estimate a self-versus-peer performance delta on paired tasks. | Not met as an operational Ψ measurement. Treat the current score only as an internal-process replay score. |
| Self-related information must be useful only when the system tracks itself as an object in its model, not merely because extra context was provided | Section 3 | A forecast of explicit memory and candidate-count state changes query selection on the single World A replay. There is no task that isolates self-tracking from extra context. | Open. Construct discriminating tasks and compare against ordinary context conditioning and pattern-completion controls. |
| Matched information content, structural complexity, length, and downstream question | Sections 2(c), 3 | Arms share six-query and 18-action-transition caps; that does not match the contents, lengths, or difficulty of self/peer perturbations. | Not met. Pair self and non-self materials, hold input length and structure fixed, and audit content equivalence before scoring. |
| Matched task difficulty | Sections 2(c), 3 | All arms use one deterministic target and the same finite query pool, but there is no calibrated paired-task difficulty design. | Not met. Use counterbalanced task variants and predeclared difficulty checks. |
| Control for parameter count, context length, benchmark performance, and general capability | Section 2(a); Section 5(2) | One software observer is evaluated on one fixed World A; no system-scale or capability sample is present. | Not met. Sample multiple systems, predefine capability covariates, and test residual effect after controls. |
| Persistent or accessible self-referential state must matter | Section 2(b); Sections 3 and 5(4) | The observer has an explicit persistent FIFO memory and predicts its eviction and posterior size. | Partial mechanism resemblance only. The explicit buffer is not evidence that a general system represents its own prior state in the proposal’s sense. |
| Exclude ordinary pattern completion without persistent/accessed self-state | Section 2(b); Section 5(4) | The prototype uses explicit finite-state simulation and a declared candidate family, not an LLM completion task. It has no architecture-verified non-self-modeling comparison. | Not tested. Add a control whose architecture is verified not to represent its own prior state, and test whether the task remains solvable by immediate-input pattern completion. |
| Independent task variants must reproduce the effect | Section 5(3); Appendix | The replay is one target and a fixed query pool. Its six acquisition steps are not independent task variants. | Not met. Construct, freeze, and independently score multiple variants; replicate across targets and systems. |
| Architecture-verified non-self-modeling controls must not show the same advantage | Section 5(4) | Active-information ablation and forecast-computation sham are policy controls. They do not establish absence of self-state representation by architecture. The oracle is privileged and excluded from observational comparison. | Not met. Add a genuinely non-self-modeling control, verify its architecture independently, and preserve matched resources. |
| Freeze estimator, exclusions, stopping, missingness, randomization, and thresholds before outcome access | Sections 3 and 5; Appendix | Phase II-B v0.2 is explicitly a development specification, not frozen for confirmatory scoring. | Not met. A new prospective protocol must be versioned and hashed before confirmatory data are accessed. |
| Positive result must not be described as consciousness or cosmological validation | Abstract; Sections 1 and 4 | Repository claim boundaries explicitly separate self-process prediction, consciousness, physical reconstruction, and cosmology. | Satisfied as a reporting boundary; no positive Ψ result exists. |
| Any one stated falsification condition rejects the specific metric | Section 5 | No registered Ψ metric or confirmatory run exists to evaluate the four conditions. | Open. Encode the four conditions as predeclared failure gates and report a null or rejection if any one is met. |

## Complete exclusion and falsification inventory

The proposal excludes a Ψ interpretation if the apparent result:

1. tracks parameter count, context length, or benchmark performance without controlling for them;
2. can be reproduced without persistent or accessible self-referential state by pattern completion over immediate input; or
3. depends on unmatched task difficulty, information content, or length.

It rejects or treats the metric as uninformative if:

1. the advantage disappears after task difficulty and information content are matched;
2. model scale or general capability fully predicts the effect, with no residual;
3. the effect fails across independently constructed task variants; or
4. a system whose architecture is verified not to represent its own prior state shows the same advantage.

Any one falsification condition is sufficient. The proposed positive conclusion is limited to a reproducible behavioral difference in the tested systems under those controls; it is not a consciousness result and does not validate recursive cosmology.

## Phase II-B conclusion

The current observer has a persistent, explicit internal buffer; predicts its memory update and the candidate count after possible acquisitions; routes that forecast into query selection; and receives an independent log-replay check. The self-model arm changes the selected query sequence relative to the active ablation on one target. The work records query, transition, candidate-scan, trace, prediction, and memory-operation counts.

However, its forecast adds computation, the target count is one, task information and difficulty are not matched as self/peer conditions, no general-capability adjustment exists, no task variants are independently replicated, and no architecture-verified non-self-modeling control exists. It therefore does **not** satisfy the original Ψ proposal, does not produce a Ψ measurement, and does not support a Ψ effect or consciousness claim.

The existing DesignLab confirmatory experiment and its frozen analysis are not modified by this traceability work. A separate prospective research specification is in PHASE_III_RESEARCH_SPECIFICATION.md.