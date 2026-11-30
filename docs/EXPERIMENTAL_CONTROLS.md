# Experimental controls and falsification

## Current development evidence

`experiments/self_model_development.py` evaluates one fixed finite target, World A. It includes a forecast-guided self-model arm, ordinary active-identification ablation, forecast-computation sham, and privileged oracle upper bound. The self-process score is independently replayed from logs and is not defined by world reconstruction accuracy. The forecast changes the next-query ranking in this run.

This is feasibility evidence only. The active and sham arms have the same query and transition caps but their total computation is not matched; the observer's forecast adds computation. One target cannot estimate effect size, calibration, generalization, or statistical power. No confirmatory result or benefit claim follows.

## Gates before confirmatory scoring

No confirmatory target or split has been generated or scored. A new protocol version must first freeze and pass these gates:

1. Build a multi-target sampling frame with development and confirmatory data separated before scoring.
2. Use counterbalanced self-versus-peer probes with independently scored predictions; correct response and selection biases, and include negative controls.
3. Freeze estimands, randomization, exclusions, missing-data handling, stopping, power analysis, calibration checks, and null simulations before target access.
4. Match information and computation budgets across self-model, ordinary active-identification, ablation, and sham arms, including self-probe costs; otherwise report a preregistered equal-resource frontier.
5. Independently replay internal predictions of memory state, acquisition policy, and computational limits. Keep those scores separate from world-output prediction, hidden-state reconstruction, transition-law fidelity, interventional fidelity, and full causal reconstruction.
6. Use controlled fast/slow memory interventions and matched retention ablations only after their information and compute budgets are accounted for.
7. Include target-blind dry runs, fresh development targets, frozen acceptance thresholds, and independent analysis code. Keep any oracle privileged information outside the primary comparison.
8. Validate the executable under ordinary Python, `-O`, and `-OO`, and pin source and environment digests.

The PSI benchmark supplies counterbalanced self-versus-peer and bias-correction ideas; DesignLab supplies frozen-plan, null, and power-analysis methods. STRENGTH supplies ideas for retention interventions, not evidence for its open H4 hypothesis. None of those repositories is modified or treated as a dependency here. Details and license scope are in `docs/ECOSYSTEM_AUDIT_PHASE2B.md`.

## Decision

The v0.2 file is a development specification, not a preregistered protocol. It is not frozen for confirmatory use because budget matching, a multi-target design, counterbalanced peer probes, calibrated acceptance gates, and power analysis are not complete. The v0.1 text and digest remain historical. Confirmatory scoring stays blocked until a new protocol passes the gates above; elapsed time or successful code execution does not satisfy them.
