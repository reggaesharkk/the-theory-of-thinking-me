"""Development-only self-model/active-identification replay with full resource accounting."""

from __future__ import annotations

import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from artificial_world.machine import (  # noqa: E402
    WORLD_A,
    MooreMachine,
    all_three_state_candidates,
    behavior_distance,
    query_set,
    table_distance_v2,
)
from artificial_world.self_model import DevelopmentSelfModelingObserver, oracle_query  # noqa: E402


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def independent_memory_audit(rows: list[dict[str, object]], capacity: int) -> dict[str, object]:
    """Recompute each predicted buffer/count without using observer internals."""
    family = tuple(all_three_state_candidates())
    memory: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    correct = 0
    audit_rows = []
    candidate_tables_scanned = 0
    candidate_trace_simulations = 0
    candidate_output_symbol_predictions = 0
    candidate_transition_predictions = 0
    for index, row in enumerate(rows):
        query = tuple(row["actual_query"])
        output = tuple(row["observed_output_trace"])
        before = tuple(q for q, _ in memory)
        predicted_before = tuple(tuple(q) for q in row["buffer_before"])
        require(predicted_before == before, f"buffer-before mismatch on step {index}")
        predicted_evictions = int(len(memory) >= capacity)
        require(predicted_evictions == row["predicted_eviction_count"],
                f"eviction prediction mismatch on step {index}")
        memory = [*memory, (query, output)]
        if len(memory) > capacity:
            memory = memory[-capacity:]
        retained = tuple(q for q, _ in memory)
        predicted_retained = tuple(tuple(q) for q in row["predicted_retained_queries"])
        require(predicted_retained == retained, f"retained-buffer mismatch on step {index}")
        actual_count = 0
        for candidate in family:
            candidate_tables_scanned += 1
            matches = True
            for actions, expected in memory:
                candidate_trace_simulations += 1
                candidate_output_symbol_predictions += len(actions) + 1
                candidate_transition_predictions += len(actions)
                if candidate.run(actions) != expected:
                    matches = False
                    break
            actual_count += int(matches)
        predicted_count = row["predicted_candidate_count_after_memory_update"]
        require(actual_count == predicted_count, f"forecasted candidate count mismatch on step {index}")
        correct += 1
        audit_rows.append({
            "step": index,
            "buffer_entries": len(memory),
            "evictions": predicted_evictions,
            "candidate_count_recomputed": actual_count,
            "prediction_correct": True,
        })
    return {
        "scored_internal_state_predictions": len(rows),
        "exact_predictions": correct,
        "accuracy": correct / len(rows) if rows else None,
        "resource_costs": {
            "candidate_tables_scanned": candidate_tables_scanned,
            "candidate_trace_simulations": candidate_trace_simulations,
            "candidate_output_symbol_predictions": candidate_output_symbol_predictions,
            "candidate_transition_predictions": candidate_transition_predictions,
        },
        "independent_replay_rows": audit_rows,
        "score_definition": "buffer eviction, retained queries, and candidate count after each acquired output; independent of reconstruction fidelity",
    }


def run_arm(mode: str) -> dict[str, object]:
    observer = DevelopmentSelfModelingObserver(
        memory_capacity=3,
        max_queries=6,
        max_transitions=18,
        query_max_length=3,
    )
    for _ in range(observer.max_queries):
        forecast = observer.choose_query(mode)  # type: ignore[arg-type]
        observer.acquire(WORLD_A, forecast, mode=mode)  # type: ignore[arg-type]

    proposal = observer.propose()
    final_hypotheses = observer._hypotheses()
    heldout = tuple(q for q in query_set(4) if q not in observer.used_queries)
    audit = independent_memory_audit(observer.log, observer.memory_capacity)
    costs = {
        "candidate_tables_materialized_for_declared_prior": len(observer.family),
        "query_candidates_scored": observer.query_candidates_scored,
        "world_queries": len(observer.world_outputs),
        "resets": observer.resets,
        "world_action_transitions": observer.action_transitions,
        "observed_world_output_symbols_including_reset_outputs": observer.world_output_symbols,
        "candidate_tables_scanned_for_current_state_and_updates": observer.candidate_tables_scanned,
        "candidate_trace_simulations_for_current_state_and_updates": observer.candidate_trace_simulations,
        "candidate_output_symbol_predictions_for_current_state_and_updates": observer.candidate_output_symbol_predictions,
        "candidate_transition_predictions_for_current_state_and_updates": observer.candidate_transition_simulations,
        "candidate_policy_trace_simulations": observer.policy_trace_simulations,
        "candidate_policy_output_symbol_predictions": observer.policy_output_symbol_predictions,
        "candidate_policy_transition_predictions": observer.policy_transition_predictions,
        "self_model_policy_probes": observer.self_model_policy_probes,
        "forecast_candidate_tables_scanned": observer.forecast_candidate_tables_scanned,
        "forecast_candidate_trace_simulations": observer.forecast_trace_simulations,
        "forecast_filter_comparisons": observer.forecast_filter_comparisons,
        "forecast_candidate_output_symbol_predictions": observer.forecast_output_symbol_predictions,
        "forecast_candidate_transition_predictions": observer.forecast_transition_simulations,
        "buffer_writes": observer.buffer_writes,
        "buffer_evictions": observer.buffer_evictions,
        "independent_audit_candidate_tables_scanned": audit["resource_costs"]["candidate_tables_scanned"],
        "independent_audit_candidate_trace_simulations": audit["resource_costs"]["candidate_trace_simulations"],
        "independent_audit_candidate_output_symbol_predictions": audit["resource_costs"]["candidate_output_symbol_predictions"],
        "independent_audit_candidate_transition_predictions": audit["resource_costs"]["candidate_transition_predictions"],
        "heldout_scoring_queries": len(heldout),
        "heldout_target_output_symbols_for_scoring": sum(len(q) + 1 for q in heldout),
        "heldout_proposal_output_symbols_predicted": sum(len(q) + 1 for q in heldout),
    }
    return {
        "arm": mode,
        "queries": [list(q) for q, _ in observer.world_outputs],
        "final_memory_queries": [list(q) for q, _ in observer.memory],
        "remaining_consistent_candidates": len(final_hypotheses),
        "reconstruction_candidate": {
            "transitions": [list(row) for row in proposal.transitions],
            "outputs": list(proposal.outputs),
            "reset_state": proposal.initial_state,
        },
        "rooted_table_error_exact": str(table_distance_v2(WORLD_A, proposal)),
        "heldout_output_error": behavior_distance(WORLD_A, proposal, heldout),
        "self_process_prediction": audit,
        "resource_costs": costs,
        "step_log": observer.log,
    }


def run_oracle_upper_bound() -> dict[str, object]:
    """Run a privileged query-choice upper bound and expose its hidden-output cost."""
    family = tuple(all_three_state_candidates())
    query_pool = tuple(q for q in query_set(3) if q)
    memory: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    used: set[tuple[int, ...]] = set()
    transitions = output_symbols = resets = 0
    hidden_lookups = hidden_symbols = candidate_prediction_calls = 0
    queries = []
    for _ in range(6):
        hypotheses = tuple(
            candidate for candidate in family
            if all(candidate.run(q) == result for q, result in memory)
        )
        choices = tuple(q for q in query_pool if q not in used and transitions + len(q) <= 18)
        hidden_lookups += len(choices)
        hidden_symbols += sum(len(q) + 1 for q in choices)
        candidate_prediction_calls += len(hypotheses) * len(choices)
        query = oracle_query(WORLD_A, hypotheses, choices)
        result = WORLD_A.run(query)
        queries.append(list(query))
        used.add(query)
        memory.append((query, result))
        if len(memory) > 3:
            memory = memory[-3:]
        transitions += len(query)
        output_symbols += len(result)
        resets += 1
    return {
        "arm": "oracle_privileged_upper_bound",
        "queries": queries,
        "resource_costs": {
            "world_queries": len(queries),
            "resets": resets,
            "world_action_transitions": transitions,
            "observed_world_output_symbols_including_reset_outputs": output_symbols,
            "privileged_hidden_target_query_lookups": hidden_lookups,
            "privileged_hidden_target_output_symbols_disclosed_before_selection": hidden_symbols,
            "candidate_query_trace_simulations": candidate_prediction_calls,
        },
        "claim_boundary": "Upper bound only; privileged hidden-target outputs are counted separately and make it incomparable to the observational arms.",
    }


def main() -> None:
    arms = [run_arm(mode) for mode in ("self_model", "ablation", "sham")]
    oracle = run_oracle_upper_bound()
    query_sets = {arm["arm"]: tuple(tuple(q) for q in arm["queries"]) for arm in arms}
    result = {
        "evidence_class": "DEVELOPMENT_FEASIBILITY_ONLY",
        "target": "World A only; deliberately excluded from any confirmatory cohort",
        "machine_semantics": "Moore machine with state-attached outputs",
        "configuration": {
            "memory_capacity": 3,
            "max_queries": 6,
            "transition_budget_cap": 18,
            "candidate_family": "all 5,832 labeled tables",
            "acquisition_pool": "reset strings of lengths 1 through 3",
            "heldout_pool": "reset strings through length 4, excluding acquired queries",
        },
        "arms": arms,
        "oracle_upper_bound": oracle,
        "causal_relevance_check": {
            "self_model_changed_acquisition_order_vs_ablation": query_sets["self_model"] != query_sets["ablation"],
            "interpretation": "The memory forecast is used in the acquisition score; this single development target cannot establish benefit.",
        },
        "claim_boundary": [
            "The internal self-process score is exact replay agreement for buffer eviction, retained queries, and posterior size; it is not defined from world reconstruction error.",
            "The independent auditor recomputes those internal predictions from the log.",
            "This is a software prototype, not a validated cognitive self-model and not a confirmatory study.",
            "No significance test, population estimate, or claim of improved world reconstruction is made.",
        ],
    }
    if not result["causal_relevance_check"]["self_model_changed_acquisition_order_vs_ablation"]:
        raise RuntimeError("self-model ablation did not alter acquisition on the selected development target")
    output_dir = Path(os.environ.get(
        "THEORY_OF_ME_PHASE2B_OUTPUT_DIR",
        Path(__file__).resolve().parents[1] / "evidence" / "phase2b",
    ))
    output = output_dir / "self_model_development.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
