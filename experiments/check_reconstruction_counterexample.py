"""Verify a fixed-budget counterexample to nonexpansiveness of C_B."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from artificial_world.machine import MealyMachine, causal_distance, reconstruct


def minimum_table_mismatch_count(left: MealyMachine, right: MealyMachine) -> int:
    n = left.n_states
    best = n * 3 + 1
    for permutation in permutations(range(n)):
        errors = sum(left.outputs[i] != right.outputs[permutation[i]] for i in range(n))
        errors += sum(
            permutation[left.transitions[i][action]] != right.transitions[permutation[i]][action]
            for i in range(n) for action in (0, 1)
        )
        errors += int(permutation[left.initial_state] != right.initial_state)
        best = min(best, errors)
    return best


def main() -> None:
    budget = ((), (0,), (1,))
    u = MealyMachine(((2, 1), (0, 1), (0, 1)), (0, 1, 1), 0)
    v = MealyMachine(((2, 1), (2, 1), (1, 1)), (1, 1, 0), 0)
    cu, n_u, searched_u = reconstruct(u, budget)
    cv, n_v, searched_v = reconstruct(v, budget)
    denominator = 10
    source_count = minimum_table_mismatch_count(u, v)
    image_count = minimum_table_mismatch_count(cu, cv)
    assert source_count == 2 and image_count == 3
    assert causal_distance(u, v) == float(Fraction(source_count, denominator))
    assert causal_distance(cu, cv) == float(Fraction(image_count, denominator))
    assert searched_u == searched_v == 5832
    result = {
        "classification": "COUNTEREXAMPLE",
        "budget_sequences": [list(sequence) for sequence in budget],
        "distance_denominator": denominator,
        "U": {"transitions": u.transitions, "outputs": u.outputs, "initial_state": u.initial_state},
        "V": {"transitions": v.transitions, "outputs": v.outputs, "initial_state": v.initial_state},
        "C_B_U": {"transitions": cu.transitions, "outputs": cu.outputs, "initial_state": cu.initial_state},
        "C_B_V": {"transitions": cv.transitions, "outputs": cv.outputs, "initial_state": cv.initial_state},
        "consistent_candidates": [n_u, n_v],
        "candidate_searches": [searched_u, searched_v],
        "D_U_V_exact": f"{source_count}/{denominator}",
        "D_U_V": float(Fraction(source_count, denominator)),
        "D_CBU_CBV_exact": f"{image_count}/{denominator}",
        "D_CBU_CBV": float(Fraction(image_count, denominator)),
        "expansion_ratio_exact": f"{image_count}/{source_count}",
        "expansion_ratio": float(Fraction(image_count, source_count)),
        "nonexpansive": image_count <= source_count,
    }
    out = Path(__file__).resolve().parents[1] / "evidence" / "operator_counterexample.json"
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
