"""Replay the historical and corrected finite table-distance counterexamples.

The search uses all 5,832 canonical reset-at-0 Moore machines. Its corrected
metric fixes the reset state under state renaming; the historical v1 metric is
kept solely to make the earlier result reproducible.
"""

from __future__ import annotations

import json
import os
from fractions import Fraction
from itertools import permutations
from math import log2
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from artificial_world.machine import (  # noqa: E402
    MooreMachine,
    all_three_state_candidates,
    table_distance_v1,
    table_distance_v2,
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def rule_vector(machine: MooreMachine) -> tuple[int, ...]:
    return tuple(machine.outputs) + tuple(x for row in machine.transitions for x in row)


def rooted_relabel_vector(machine: MooreMachine, permutation: tuple[int, ...]) -> tuple[int, ...]:
    inverse = [0] * machine.n_states
    for source, target in enumerate(permutation):
        inverse[target] = source
    return tuple(machine.outputs[permutation[i]] for i in range(machine.n_states)) + tuple(
        inverse[machine.transitions[permutation[i]][action]]
        for i in range(machine.n_states)
        for action in (0, 1)
    )


def rooted_witness_until_found(
    budget: tuple[tuple[int, ...], ...],
) -> tuple[MooreMachine, MooreMachine, MooreMachine, MooreMachine, int, int, dict[str, int]]:
    costs = {
        "candidate_tables_enumerated_for_signatures": 0,
        "candidate_query_traces_simulated_for_signatures": 0,
        "candidate_output_symbols_predicted_for_signatures": 0,
        "candidate_action_transitions_simulated_for_signatures": 0,
        "selector_rooted_distance_calls": 0,
        "selector_rooted_relabelings_checked": 0,
        "selector_rooted_table_entry_comparisons": 0,
        "candidate_group_pairs_checked": 0,
        "candidate_table_pairs_compared": 0,
        "candidate_pair_table_entry_mismatch_comparisons": 0,
        "rooted_relabelled_candidate_tables_constructed": 0,
        "rooted_relabelled_table_entries_constructed": 0,
    }
    groups: dict[tuple[tuple[int, ...], ...], list[MooreMachine]] = {}
    for machine in all_three_state_candidates():
        costs["candidate_tables_enumerated_for_signatures"] += 1
        traces = []
        for query in budget:
            trace = machine.run(query)
            costs["candidate_query_traces_simulated_for_signatures"] += 1
            costs["candidate_output_symbols_predicted_for_signatures"] += len(trace)
            costs["candidate_action_transitions_simulated_for_signatures"] += len(query)
            traces.append(trace)
        signature = tuple(traces)
        groups.setdefault(signature, []).append(machine)

    signatures = list(groups)
    proposals = {
        signature: min(
            machines,
            key=lambda machine: (machine.transitions, machine.outputs, machine.initial_state),
        )
        for signature, machines in groups.items()
    }
    rooted_permutations = tuple(p for p in permutations(range(3)) if p[0] == 0)

    for left_index, left_signature in enumerate(signatures):
        left_group = groups[left_signature]
        left_vectors = np.asarray([rule_vector(m) for m in left_group], dtype=np.int8)
        for right_signature in signatures[left_index + 1:]:
            left_proposal = proposals[left_signature]
            right_proposal = proposals[right_signature]
            costs["selector_rooted_distance_calls"] += 1
            output_count = 9
            for permutation in rooted_permutations:
                costs["selector_rooted_relabelings_checked"] += 1
                costs["selector_rooted_table_entry_comparisons"] += 9
                errors = sum(
                    left_proposal.outputs[i] != right_proposal.outputs[permutation[i]]
                    for i in range(3)
                )
                errors += sum(
                    permutation[left_proposal.transitions[i][action]]
                    != right_proposal.transitions[permutation[i]][action]
                    for i in range(3)
                    for action in (0, 1)
                )
                output_count = min(output_count, errors)
            costs["candidate_group_pairs_checked"] += 1
            if output_count == 0:
                continue
            right_group = groups[right_signature]
            best_count = 10
            best_pair: tuple[int, int] | None = None
            for permutation in rooted_permutations:
                costs["rooted_relabelled_candidate_tables_constructed"] += len(right_group)
                costs["rooted_relabelled_table_entries_constructed"] += len(right_group) * 9
                right_vectors = np.asarray(
                    [rooted_relabel_vector(m, permutation) for m in right_group],
                    dtype=np.int8,
                )
                costs["candidate_table_pairs_compared"] += len(left_group) * len(right_group)
                costs["candidate_pair_table_entry_mismatch_comparisons"] += (
                    len(left_group) * len(right_group) * 9
                )
                mismatch = np.count_nonzero(
                    left_vectors[:, None, :] != right_vectors[None, :, :], axis=2
                )
                flat = int(mismatch.argmin())
                count = int(mismatch.flat[flat])
                if count < best_count:
                    best_count = count
                    best_pair = np.unravel_index(flat, mismatch.shape)
                if best_count < output_count:
                    break
            if best_count < output_count:
                require(best_pair is not None, "missing source witness indices")
                return (
                    left_group[best_pair[0]],
                    right_group[best_pair[1]],
                    left_proposal,
                    right_proposal,
                    best_count,
                    output_count,
                    costs,
                )
    raise RuntimeError("exhaustive rooted search found no expansion witness")


def machine_record(machine: MooreMachine) -> dict[str, object]:
    return {
        "transitions": [list(row) for row in machine.transitions],
        "outputs": list(machine.outputs),
        "reset_state": machine.initial_state,
    }


def instrumented_reconstruct(
    target: MooreMachine,
    budget: tuple[tuple[int, ...], ...],
    costs: dict[str, int],
) -> tuple[MooreMachine, int, int]:
    observations = tuple((query, target.run(query)) for query in budget)
    costs["measured_world_resets"] += len(budget)
    costs["measured_world_action_transitions"] += sum(map(len, budget))
    costs["measured_world_output_symbols_including_resets"] += sum(
        len(query) + 1 for query in budget
    )
    consistent = []
    for candidate in all_three_state_candidates():
        costs["candidate_tables_scanned_for_reconstruction"] += 1
        matches = True
        for actions, expected in observations:
            costs["candidate_trace_simulations_for_reconstruction"] += 1
            costs["candidate_output_symbols_predicted_for_reconstruction"] += len(actions) + 1
            costs["candidate_transitions_simulated_for_reconstruction"] += len(actions)
            if candidate.run(actions) != expected:
                matches = False
                break
        if matches:
            consistent.append(candidate)
    if not consistent:
        raise RuntimeError("instrumented reconstruction found no consistent candidate")
    proposal = min(consistent, key=lambda m: (m.transitions, m.outputs, m.initial_state))
    return proposal, len(consistent), 5832


def main() -> None:
    budget = ((), (0,), (1,))
    reconstruction_costs = {
        "measured_world_resets": 0,
        "measured_world_action_transitions": 0,
        "measured_world_output_symbols_including_resets": 0,
        "candidate_tables_scanned_for_reconstruction": 0,
        "candidate_trace_simulations_for_reconstruction": 0,
        "candidate_output_symbols_predicted_for_reconstruction": 0,
        "candidate_transitions_simulated_for_reconstruction": 0,
    }

    # Historical pair and its v1 result: preserve the original 2/10 -> 3/10.
    old_u = MooreMachine(((2, 1), (0, 1), (0, 1)), (0, 1, 1), 0)
    old_v = MooreMachine(((2, 1), (2, 1), (1, 1)), (1, 1, 0), 0)
    old_cu, old_nu, old_searched_u = instrumented_reconstruct(old_u, budget, reconstruction_costs)
    old_cv, old_nv, old_searched_v = instrumented_reconstruct(old_v, budget, reconstruction_costs)
    old_v1 = {
        "source": str(table_distance_v1(old_u, old_v)),
        "reconstructed": str(table_distance_v1(old_cu, old_cv)),
    }
    old_v2 = {
        "source": str(table_distance_v2(old_u, old_v)),
        "reconstructed": str(table_distance_v2(old_cu, old_cv)),
    }
    require(old_v1 == {"source": "1/5", "reconstructed": "3/10"},
            f"legacy v1 replay changed: {old_v1}")
    require(old_v2 == {"source": "4/9", "reconstructed": "1/3"},
            f"rooted v2 replay changed: {old_v2}")
    require(old_searched_u == old_searched_v == 5832 and old_nu > 0 and old_nv > 0,
            "legacy pair search did not cover the declared hypothesis family")

    # Exhaustively search every observation signature and candidate pair for a
    # witness under the corrected reset-preserving distance.
    u, v, cu, cv, source_count, image_count, search_costs = rooted_witness_until_found(budget)
    require(source_count == 1 and image_count == 2,
            f"corrected witness changed: {source_count}/9 -> {image_count}/9")
    require(table_distance_v2(u, v) == Fraction(source_count, 9),
            "corrected source distance mismatch")
    require(table_distance_v2(cu, cv) == Fraction(image_count, 9),
            "corrected reconstruction distance mismatch")
    require(tuple(u.run(q) for q in budget) != tuple(v.run(q) for q in budget),
            "corrected witness worlds must have distinct observations")

    info_group_sizes: dict[tuple[tuple[int, ...], ...], int] = {}
    information_replay_costs = {
        "candidate_tables_scanned": 0,
        "candidate_query_traces_simulated": 0,
        "candidate_output_symbols_predicted": 0,
        "candidate_transitions_simulated": 0,
    }
    for candidate in all_three_state_candidates():
        information_replay_costs["candidate_tables_scanned"] += 1
        traces = []
        for query in budget:
            trace = candidate.run(query)
            information_replay_costs["candidate_query_traces_simulated"] += 1
            information_replay_costs["candidate_output_symbols_predicted"] += len(trace)
            information_replay_costs["candidate_transitions_simulated"] += len(query)
            traces.append(trace)
        signature = tuple(traces)
        info_group_sizes[signature] = info_group_sizes.get(signature, 0) + 1
    u_signature = tuple(u.run(query) for query in budget)
    v_signature = tuple(v.run(query) for query in budget)
    u_posterior = info_group_sizes[u_signature]
    v_posterior = info_group_sizes[v_signature]
    expected_posterior_entropy = sum(
        size / 5832 * log2(size) for size in info_group_sizes.values()
    )
    information = {
        "prior": "uniform over 5832 labeled tables",
        "prior_entropy_bits": log2(5832),
        "number_of_transcript_signatures": len(info_group_sizes),
        "expected_posterior_entropy_bits": expected_posterior_entropy,
        "expected_information_gain_bits": log2(5832) - expected_posterior_entropy,
        "U_posterior_candidate_count": u_posterior,
        "U_self_information_bits": log2(5832 / u_posterior),
        "V_posterior_candidate_count": v_posterior,
        "V_self_information_bits": log2(5832 / v_posterior),
        "meaning": "Finite-family information accounting only; no general mutual-information or consciousness claim.",
    }

    result = {
        "evidence_class": "EXACT_FINITE_WITNESS",
        "candidate_search_scope": "All 5,832 labeled candidates are enumerated and grouped by exact transcripts. Ordered class pairs and their candidate pairs are checked until the first verified expansion witness. The search stops at that witness; it does not rank every witness or claim none others exist.",
        "machine_semantics": "Moore: output is attached to each state, including reset",
        "candidate_family": {
            "state_count": 3,
            "actions": 2,
            "binary_state_outputs": True,
            "reset_state": 0,
            "labeled_tables": 3**6 * 2**3,
            "isomorphism_quotient": "not counted as a separate family size",
        },
        "query_budget": {
            "queries_per_world": [list(q) for q in budget],
            "query_count_per_world": len(budget),
            "transitions_per_world": sum(map(len, budget)),
            "output_symbols_per_world_including_each_reset": sum(len(q) + 1 for q in budget),
            "resets_per_world": len(budget),
            "candidate_consistency_evaluations_per_pair": 2 * 5832,
        },
        "information_accounting": information,
        "computational_costs": {
            "historical_pair_reconstruction": reconstruction_costs,
            "corrected_v2_search_through_first_witness": search_costs,
            "information_partition_replay": information_replay_costs,
            "validation_metric_calls": {
                "legacy_v1_distance_calls": 2,
                "legacy_v1_state_permutations_checked": 12,
                "legacy_v1_table_entry_and_reset_mismatch_checks": 120,
                "rooted_v2_distance_calls_for_historical_pair_and_witness": 4,
                "rooted_v2_state_permutations_checked": 8,
                "rooted_v2_table_entry_mismatch_checks": 72,
            },
            "corrected_witness_world_query_cost": {
                "worlds": 2,
                "resets": 2 * len(budget),
                "action_transitions": 2 * sum(map(len, budget)),
                "observed_output_symbols_including_resets": 2 * sum(len(q) + 1 for q in budget),
            },
            "definition": "Counts are explicit candidate scans, simulated query traces, predicted output and transition symbols, or rooted table-entry comparisons. They exclude interpreter instructions and JSON serialization.",
        },
        "distance_v1_legacy": {
            "definition": "minimum output/transition mismatches plus reset mismatch over all state permutations, divided by 3n+1",
            "historical_pair": {
                "U": machine_record(old_u),
                "V": machine_record(old_v),
                "C_U": machine_record(old_cu),
                "C_V": machine_record(old_cv),
                "D_U_V_exact": "2/10",
                "D_CU_CV_exact": "3/10",
                "expansion_ratio": "3/2",
            },
        },
        "distance_v2_rooted": {
            "definition": "minimum output/transition mismatches over permutations fixing the reset state, divided by 3n",
            "legacy_pair_replay": {
                "U": machine_record(old_u),
                "V": machine_record(old_v),
                "C_U": machine_record(old_cu),
                "C_V": machine_record(old_cv),
                "D_U_V_exact": "4/9",
                "D_CU_CV_exact": "3/9",
                "legacy_expansion_does_not_transfer": True,
            },
            "new_exhaustive_witness": {
                "U": machine_record(u),
                "V": machine_record(v),
                "C_U": machine_record(cu),
                "C_V": machine_record(cv),
                "D_U_V_exact": f"{source_count}/9",
                "D_CU_CV_exact": f"{image_count}/9",
                "expansion_ratio": f"{image_count}/{source_count}",
                "distinct_observation_signatures": True,
            },
        },
        "selector": "lexicographically first candidate consistent with all declared reset observations",
        "limitations": [
            "The root-preserving table metric is a metric only after quotienting by rooted state isomorphism; on labeled tables it is a pseudometric.",
            "This finite counterexample concerns this selector, query budget, machine family, and table distance.",
            "It does not establish or refute contraction for other metrics or selectors.",
        ],
    }
    output_dir = Path(os.environ.get(
        "THEORY_OF_ME_PHASE2B_OUTPUT_DIR",
        Path(__file__).resolve().parents[1] / "evidence" / "phase2b",
    ))
    output = output_dir / "operator_counterexample_v2.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
