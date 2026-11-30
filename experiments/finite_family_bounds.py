"""Exact observation classes and minimax errors for declared finite budgets."""

from __future__ import annotations

import json
import os
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from artificial_world.machine import MooreMachine, all_three_state_candidates, query_set
from experiments.check_reconstruction_counterexample import rule_vector, rooted_relabel_vector


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def exact_rooted_distance_matrix(
    candidates: tuple[MooreMachine, ...],
) -> np.ndarray:
    """Return integer mismatch counts; division by 9 is applied only for reporting."""
    vectors = np.asarray([rule_vector(machine) for machine in candidates], dtype=np.int8)
    n = len(candidates)
    result = np.full((n, n), 9, dtype=np.uint8)
    rooted_permutations = tuple(p for p in permutations(range(3)) if p[0] == 0)
    transformed = [
        np.asarray([rooted_relabel_vector(machine, p) for machine in candidates], dtype=np.int8)
        for p in rooted_permutations
    ]
    block_size = 128
    for start in range(0, n, block_size):
        left = vectors[start:start + block_size]
        best = np.full((len(left), n), 9, dtype=np.uint8)
        for right in transformed:
            mismatches = np.count_nonzero(left[:, None, :] != right[None, :, :], axis=2)
            best = np.minimum(best, mismatches.astype(np.uint8))
        result[start:start + len(left)] = best
    if not np.array_equal(result, result.T):
        raise RuntimeError("rooted quotient distance matrix is not symmetric")
    if np.any(np.diag(result) != 0):
        raise RuntimeError("rooted quotient distance matrix has nonzero diagonal")
    return result


def candidate_key(machine: MooreMachine) -> tuple[object, ...]:
    return machine.transitions, machine.outputs, machine.initial_state


def summarize_budget(
    candidates: tuple[MooreMachine, ...],
    distances: np.ndarray,
    queries: tuple[tuple[int, ...], ...],
) -> dict[str, object]:
    groups: dict[tuple[tuple[int, ...], ...], list[int]] = {}
    for index, machine in enumerate(candidates):
        signature = tuple(machine.run(query) for query in queries)
        groups.setdefault(signature, []).append(index)

    max_class_size = 0
    target_count_in_ambiguous_classes = 0
    selector_error_total = 0
    selector_error_max = 0
    minimax_radius_max = 0
    class_diameters: list[int] = []
    exact_recovery_classes = 0
    for indices in groups.values():
        idx = np.asarray(indices, dtype=np.int64)
        within = distances[np.ix_(idx, idx)]
        size = len(indices)
        max_class_size = max(max_class_size, size)
        if size > 1:
            target_count_in_ambiguous_classes += size
        diameter = int(within.max())
        class_diameters.append(diameter)
        if diameter == 0:
            exact_recovery_classes += 1
        selector_local = min(range(size), key=lambda j: candidate_key(candidates[indices[j]]))
        selector_errors = within[:, selector_local]
        selector_error_total += int(selector_errors.sum())
        selector_error_max = max(selector_error_max, int(selector_errors.max()))
        minimax_radius_max = max(minimax_radius_max, int(within.max(axis=0).min()))

    total = len(candidates)
    return {
        "query_count": len(queries),
        "reset_count": len(queries),
        "action_transitions": sum(len(q) for q in queries),
        "observed_output_symbols_including_each_reset": sum(len(q) + 1 for q in queries),
        "candidate_tables": total,
        "candidate_trace_output_predictions_if_all_candidates_are_checked": total * sum(len(q) + 1 for q in queries),
        "candidate_transition_predictions_if_all_candidates_are_checked": total * sum(len(q) for q in queries),
        "observation_signature_count": len(groups),
        "deterministic_selector_fixed_point_count_if_consistent": len(groups),
        "largest_observation_class_size": max_class_size,
        "targets_in_non_singleton_classes": target_count_in_ambiguous_classes,
        "classes_identifiable_up_to_rooted_isomorphism": exact_recovery_classes,
        "classes_total": len(groups),
        "max_class_diameter_exact": f"{max(class_diameters)}/9",
        "max_lexicographic_selector_error_exact": f"{selector_error_max}/9",
        "uniform_target_mean_lexicographic_error_exact": str(Fraction(selector_error_total, total * 9)),
        "worst_case_minimax_radius_exact": f"{minimax_radius_max}/9",
        "exact_recovery_of_every_labeled_rule_table": all(size == 1 for size in map(len, groups.values())),
        "exact_recovery_mod_rooted_isomorphism_for_every_target": exact_recovery_classes == len(groups),
    }


def main() -> None:
    candidates = tuple(all_three_state_candidates())
    require(len(candidates) == 5832, "declared labeled Moore-machine family size changed")
    distances = exact_rooted_distance_matrix(candidates)
    budgets = {
        "one_reset_only": ((),),
        "three_queries_empty_zero_one": ((), (0,), (1,)),
        "all_queries_through_length_two": query_set(2),
        "all_queries_through_length_four": query_set(4),
    }
    result = {
        "evidence_class": "EXACT_FINITE_EXHAUSTIVE",
        "machine_semantics": "three-state deterministic Moore machine; output is attached to state",
        "labeled_tables": len(candidates),
        "isomorphism_quotient": "not counted as a separate family size",
        "metric": "rooted v2 table pseudometric; reset-preserving relabelings only; denominator 9",
        "interpretation": {
            "observation_signature_count": "number of distinct deterministic transcripts under the listed reset-query set",
            "fixed_point_count": "one selector representative per observation signature, assuming a consistent deterministic selector",
            "minimax_radius": "minimum, over consistent candidate reconstructions, of maximum rooted table error within each observation class, then maximized across classes",
            "error_bound": "an estimator cannot have worst-case class error below half that class's diameter",
        },
        "budgets": {
            name: summarize_budget(candidates, distances, queries)
            for name, queries in budgets.items()
        },
        "limitations": [
            "Counts refer to labeled tables; rooted-isomorphism equivalence is reported separately through zero distance.",
            "Uniform mean uses a uniform distribution over the 5,832 labeled tables, not over isomorphism classes.",
            "These are exact finite-family limits, not estimates for arbitrary worlds.",
        ],
    }
    output_dir = Path(os.environ.get(
        "THEORY_OF_ME_PHASE2B_OUTPUT_DIR",
        Path(__file__).resolve().parents[1] / "evidence" / "phase2b",
    ))
    output = output_dir / "finite_family_bounds.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
