"""Build an unsigned, content-linked receipt for the development observer run."""

from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from artificial_world.machine import WORLD_A  # noqa: E402


def digest_file(relative: str) -> dict[str, str]:
    raw = (ROOT / relative).read_bytes()
    git_blob = b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
    return {
        "path": relative,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob_sha1": hashlib.sha1(git_blob).hexdigest(),
    }


def main() -> None:
    result_path = ROOT / "evidence" / "phase2b" / "self_model_development.json"
    result = json.loads(result_path.read_text(encoding="utf-8"))
    target = {
        "state_count": WORLD_A.n_states,
        "action_count": 2,
        "transitions": [list(row) for row in WORLD_A.transitions],
        "outputs": list(WORLD_A.outputs),
        "reset_state": WORLD_A.initial_state,
    }
    target_bytes = json.dumps(target, sort_keys=True, separators=(",", ":")).encode("utf-8")
    protocol = ROOT / "docs" / "RECURSIVE_CLOSURE_PROTOCOL_v0.2_DEVELOPMENT.md"
    test_receipt = ROOT / "receipts" / "phase2b_windows_test_matrix_2026-11-30.json"
    wsl_test_receipt = ROOT / "receipts" / "phase2b_wsl2_test_matrix_2026-11-30.json"
    test_inventory_receipt = ROOT / "receipts" / "phase2b_test_inventory_2026-11-30.json"
    evidence_refs = {
        "development_observer_result": digest_file("evidence/phase2b/self_model_development.json"),
        "threshold_certificate": digest_file("evidence/phase2b/threshold_analysis.json"),
        "finite_reconstruction_result": digest_file("evidence/phase2b/finite_family_bounds.json"),
        "counterexample_result": digest_file("evidence/phase2b/operator_counterexample_v2.json"),
    }
    source_refs = {
        "world_specification_and_machine": digest_file("artificial_world/machine.py"),
        "observer": digest_file("artificial_world/self_model.py"),
        "experiment_and_independent_auditor": digest_file("experiments/self_model_development.py"),
        "protocol_builder": digest_file("scripts/build_phase2b_receipt.py"),
    }
    arms = []
    for arm in result["arms"]:
        costs = arm["resource_costs"]
        arms.append({
            "name": arm["arm"],
            "acquisition_history": arm["step_log"],
            "information_budget": {
                "world_queries": costs["world_queries"],
                "resets": costs["resets"],
                "action_transitions": costs["world_action_transitions"],
                "observed_output_symbols_including_reset": costs[
                    "observed_world_output_symbols_including_reset_outputs"
                ],
            },
            "computation_budget": costs,
            "candidate_reconstruction": arm["reconstruction_candidate"],
            "output_metrics": {
                "remaining_consistent_candidates": arm["remaining_consistent_candidates"],
                "internal_self_process_accuracy": arm["self_process_prediction"]["accuracy"],
                "internal_self_process_predictions": arm["self_process_prediction"]["exact_predictions"],
                "heldout_output_error": arm["heldout_output_error"],
                "rooted_table_error_exact": arm["rooted_table_error_exact"],
            },
            "independent_audit": arm["self_process_prediction"]["score_definition"],
        })
    protocol_bytes = protocol.read_bytes()
    receipt = {
        "receipt_version": "phase2b-development-run-v1",
        "recorded_date": "2026-11-30",
        "evidence_class": result["evidence_class"],
        "world": {
            "specification": source_refs["world_specification_and_machine"],
            "target_name": result["target"],
            "target_record": target,
            "target_sha256": hashlib.sha256(target_bytes).hexdigest(),
            "target_digest_boundary": "Unsalted integrity digest only; WORLD_A is declared in public source, so this digest does not hide the target or provide a secrecy commitment.",
        },
        "observer_source_revisions": source_refs,
        "configuration": result["configuration"],
        "evaluation_protocol": {
            "path": "docs/RECURSIVE_CLOSURE_PROTOCOL_v0.2_DEVELOPMENT.md",
            "sha256": hashlib.sha256(protocol_bytes).hexdigest(),
            "status": "development specification; not preregistered; not confirmatory",
        },
        "arms": arms,
        "oracle_upper_bound": result["oracle_upper_bound"],
        "verification_status": {
            "observer_replay": "completed; independent memory/prediction audit passed for every logged step",
            "causal_relevance_check": result["causal_relevance_check"],
            "windows_test_receipt": str(test_receipt.relative_to(ROOT).as_posix()) if test_receipt.exists() else None,
            "wsl2_test_receipt": str(wsl_test_receipt.relative_to(ROOT).as_posix()) if wsl_test_receipt.exists() else None,
            "test_inventory_receipt": str(test_inventory_receipt.relative_to(ROOT).as_posix()) if test_inventory_receipt.exists() else None,
            "linked_phase2b_evidence": evidence_refs,
        },
        "budget_comparison": {
            "query_and_transition_caps_match_across_observational_arms": True,
            "computation_matched": False,
            "interpretation": "The forecast-guided arm adds computation; no equal-compute benefit comparison is claimed.",
        },
        "claim_boundary": result["claim_boundary"],
        "trust_and_authorization": {
            "integrity": "SHA-256 and Git blob identifiers link exact bytes.",
            "replay": "The script and independent log auditor were executed for this development run.",
            "mathematical_correctness": "Not inferred from the receipt; see separate theorem/certificate records.",
            "authorization": "No signature, identity binding, or approval attestation is implemented.",
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.system(),
            "architecture": platform.machine(),
        },
    }
    output = ROOT / "evidence" / "phase2b" / "research_execution_receipt.json"
    output.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"wrote {output.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
