# Experimental controls and falsification

The current finite-world run is a development/identifiability demonstration. It has one fixed target, a deterministic exact observation channel, exhaustive candidate search, and no self-modeling arm. It cannot answer whether self-modeling adds predictive or reconstructive value.

The next confirmatory comparison is fixed in `RECURSIVE_CLOSURE_PROTOCOL.md`. It calls for random reconstruction, ordinary system identification, a matched non-self-modeling predictor, equal-compute search, and an oracle upper bound under equal query and computation budgets. It also specifies a disjoint development/confirmatory split, unreachable-rule negative controls, noise, partial observation, distribution shift, held-out interventions, separate self-policy accuracy, and negative or null reporting.

The protocol hash is frozen before the confirmatory run; the run has not occurred. The PSI and DesignLab experiments were not modified. Their measures are only possible future collaborators in a separately versioned integration, not dependencies or evidence in this branch.
