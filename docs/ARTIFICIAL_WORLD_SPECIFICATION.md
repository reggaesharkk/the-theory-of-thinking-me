# Artificial World A: finite Moore-machine environment

## Fixed generator and hypothesis family

World A is a deterministic three-state, two-action Moore machine. Its state set is
({0,1,2}), actions and outputs are binary, reset state is 0, and the output belongs to
the current state. A reset emits the reset state's output; each action then emits the new
state's output. Transition rows are (((1,2),(2,0),(0,1))), with state outputs ((0,1,1)).
The implementation is `artificial_world/machine.py`.

The exhaustive family has (3^6 2^3=5,832) **labeled tables**: each of six transition
entries chooses one of three destinations and each of three state outputs is binary.
Reset label 0 is fixed. The number 5,832 is not a count of isomorphism classes. Quotienting
by state renaming is used only inside the rooted table metric.

## Observations and metrics

- A reset query is a finite action string. The initial output is observed again on every
  reset, including for the empty string. Output-symbol and reset costs are recorded.
- `R_w` is fidelity (1-D_{mathrm{rooted}}(U,C_B(U))) under the rooted v2 table
  pseudometric; it is not held-out prediction accuracy.
- (Gamma_w) is normalized log candidate-count reduction under a declared uniform prior
  over the 5,832 labeled tables. It is a finite-family information proxy, not general
  mutual information.
- Held-out output accuracy is recorded on an explicit action-string set. Agreement on that
  set does not prove hidden-state or causal equivalence.
- The self-process score is separate from world reconstruction. The Phase II-B observer
  prototype predicts its own memory-buffer update and is scored on that internal prediction;
  this is a development measure, not a measure of cognition or awareness.

The old v1 distance minimized Hamming disagreement over every state permutation and then
counted a reset-mismatch penalty. The corrected v2 distance minimizes output/transition
mismatches only over permutations mapping one reset state to the other, with denominator
(3n). V2 is a metric after quotienting by rooted isomorphism and a pseudometric on labeled
tables. Both definitions and both counterexample replays are in
`evidence/phase2b/operator_counterexample_v2.json`.

## Observer and resource accounting

`FiniteStateObserver` is an exhaustive, non-self-modeling baseline. The Phase II-B
development observer adds a bounded observation buffer, predicts its own next memory
transition, and uses the predicted effect of eviction in query scoring. Its policy is
compared with an active-identification ablation and a sham forecast on a development-only
replay. The prediction is independently replay-checked against the recorded internal state.
No confirmatory comparison has run, and there is no claim that this prototype improves
world reconstruction.

Every replay records reset probes, actual world output symbols, action transitions,
candidate tables scanned, candidate-query trace simulations, self-model policy probes,
buffer writes/evictions, and held-out scoring calls. Hidden target outputs are supplied only
for the declared acquisition queries; internal simulation uses the current hypothesis set.
The finite-family lower bounds and observation-class counts are in
`evidence/phase2b/finite_family_bounds.json`.

## Limits

World A is an identifiability test bed, not a model of cognition. Direct start-state override
is an intervention distinct from reset-only observation. Machines differing only on
unreachable states can have identical reset transcripts and positive rooted table distance;
the correct target is then the observation-equivalence class. The exact finite-family
obstruction theorem and measured minimax radii are in
`docs/RECONSTRUCTION_OBSTRUCTION_THEOREM.md`.
