# Ecosystem integration decisions

The Phase II-B audit inspected all 20 accessible repositories at recorded commit snapshots. The complete source, commit, method, evidence-boundary, and rights ledger is `docs/ECOSYSTEM_AUDIT_PHASE2B.md`. Private repository details are held only in a local-only record and excluded from public output.

| Area | Decision | Reason and next gate |
| --- | --- | --- |
| Python finite-world reference | **Implemented; authoritative** | The deterministic Moore machine and exact finite enumeration are self-contained. Any later port must match traces, inputs, reconstruction choices, resource counts, and numerical results. |
| PSI self-modeling benchmark | **Reference only** | Use counterbalanced self-versus-peer probes, independent scoring, and response/selection-bias correction in a future protocol. No PSI code is imported. |
| DesignLab | **Reference only** | Use frozen plans, null simulations, and prospective power analysis. The current World A run is development-only. |
| STRENGTH retention research | **Reference only; private material excluded** | Fast/slow memory and intervention controls may inform a new design. H4 remains open; no private source or data is incorporated. |
| LRSC spectral compression | **Deferred** | Its rank certificates require the stated structured spectral worlds. They do not apply directly to arbitrary finite machines. A later study must define the hidden field, observation operator, compression map, and field-reconstruction metric, then compare equal-budget memory and pass both output-prediction and causal-reconstruction gates. |
| Navier-Stokes bridge audit | **Method reference only** | Interval-enclosure patterns may be useful for later bounds; no current enclosure needs a port and no code was copied. |
| Riemann verification projects | **Method reference only** | Exact polynomial and Sturm checks are already implemented in this repository. No external checker was copied or integrated. |
| Bounded Existence and Physics dynamical sector | **Mathematical predecessors only** | Their models provide boundary and existence proof patterns but are not equivalent systems; toolchains also differ from the pinned Lean version. No source was copied. |
| SharkByte | **Investigated; implementation deferred** | Public VM, Studio, and Lucid Dynamics interfaces were inspected. Python remains authoritative. There is no independent SharkByte observer build or state-for-state cross-platform equivalence receipt, so no compatibility claim is made. Revisit only with a bounded adapter and independent resource ledger. |
| SharkLang and Evidence Desk | **Evaluation-only; no integration** | Their inspected materials do not provide a required runtime for the present experiment. Applicable evaluation restrictions remain in force. |
| IntentSeal and Shark Protocol | **Architecture references only** | Their staged claim/evidence and lifecycle ideas inform receipts. The local receipts are unsigned integrity records, not authenticated provenance. |
| Private Certify | **Private; not integrated** | No private implementation or trial material is published. A future exact-arithmetic fixture check would need separate authorization and a rights-preserving interface. |

No ecosystem repository was modified, and no external code was copied into this branch. Integration requires a measured scientific or verification benefit, a compatibility result, and rights review; shared terminology is not sufficient.
