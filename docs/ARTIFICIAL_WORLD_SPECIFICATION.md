# Artificial World A: finite Mealy environment

## Fixed generator

World A is a deterministic three-state, two-action Mealy machine. State set is `{0,1,2}`, action set `{0,1}`, output set `{0,1}`, reset state `0`, and the output is emitted at reset and after every action. Its transition rows are `((1,2),(2,0),(0,1))` and state outputs are `(0,1,1)`. The generator and seeded noise procedure are in `artificial_world/machine.py`.

The exhaustive hypothesis family contains every three-state, two-action transition table, binary state-output table, and canonical reset state: `3^6 × 2^3 = 5832` candidates. A query is a finite action string applied after reset. This is CPU bounded, deterministic, auditable, and finite. It is a useful identifiability test bed; it is not a model of cognition.

## Observable quantities

- `Rᴡ = 1 − Dtable(U,C_B(U))`: reconstruction score under the explicitly declared table distance, minimized over state renaming while preserving reset state.
- `Γᴡ = 1 − log₂(H_B)/log₂(H_0)`: normalized reduction in log candidate count under a declared uniform prior, where `H_0=5832` and `H_B` is the consistent-candidate count. It is a finite-hypothesis information proxy, not general mutual information.
- `Ψᴡ`: held-out accuracy of an observer's predictions of its own policy/probe process, measured independently from world reconstruction. The code has a small scoring function, but the present replay uses a fixed illustrative prediction sequence; no adaptive self-modeling observer has been implemented.

`FiniteStateObserver` is a bounded non-self-modeling baseline: it stores reset queries and outputs, filters candidates, returns the first consistent proposal, and makes majority predictions with per-step confidence over the searched hypotheses. It tracks query, transition, and candidate-evaluation budgets; if a scan is truncated, its confidence is explicitly conditional on that scanned prefix. It does not choose experiments adaptively or model its own policy. The separate `Ψᴡ` scorer is not used to select candidates. A self-modeling observer and evidence that self-modeling improves reconstruction remain open gates.

## Observation, intervention, budgets, and limits

The current primary observation channel is exact, deterministic outputs. Noise can be injected by a seeded 32-bit LCG that flips outputs at a specified probability; the seed and rate are explicit. Current queries reset to state 0 and vary action strings. `MealyMachine.run` also supports specifying a start state, which can be used as a future controlled intervention, but the baseline replay does not use this capability.

The stored budget curve varies the number of reset action sequences and searches all 5832 candidate machines each time. It reports candidate evaluations, not wall-clock normalized resource usage. Held-out behavior is evaluated on longer action strings. These tests show that, for this one target, multiple hypotheses fit early observations; from 15 queries the best canonical proposals in the run have zero reported table distance and held-out behavior error. This single-target result is exploratory and not a population estimate.

Two machines that differ only on unreachable states are observationally equivalent from the reset state while having positive full-table distance. The project preserves this negative control and does not call its unseen rules identified. For such cases, the correct target is the observation-equivalence class unless controlled state-reset interventions make the hidden states reachable.
