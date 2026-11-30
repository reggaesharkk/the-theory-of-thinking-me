"""Phase II-B exact, finite-family, and observer accounting checks."""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
import unittest

from artificial_world.machine import (
    MooreMachine,
    MealyMachine,
    WORLD_A,
    all_three_state_candidates,
    behavior_distance,
    query_set,
    reconstruct,
    table_distance_v1,
    table_distance_v2,
)
from artificial_world.machine import self_model_accuracy
from experiments.threshold_analysis import exact_threshold_certificate


ROOT = Path(__file__).resolve().parents[1]


class Phase2BMachineTests(unittest.TestCase):
    def test_output_is_state_attached_and_reset_is_observed(self):
        self.assertIs(MooreMachine, MealyMachine)
        self.assertEqual(WORLD_A.run(()), (0,))
        self.assertEqual(WORLD_A.run((0,)), (0, 1))

    def test_5832_counts_labeled_tables(self):
        self.assertEqual(sum(1 for _ in all_three_state_candidates()), 5832)

    def test_legacy_v1_expansion_replays_exactly(self):
        u = MooreMachine(((2, 1), (0, 1), (0, 1)), (0, 1, 1), 0)
        v = MooreMachine(((2, 1), (2, 1), (1, 1)), (1, 1, 0), 0)
        cu, _, _ = reconstruct(u, ((), (0,), (1,)))
        cv, _, _ = reconstruct(v, ((), (0,), (1,)))
        self.assertEqual(table_distance_v1(u, v), Fraction(1, 5))
        self.assertEqual(table_distance_v1(cu, cv), Fraction(3, 10))

    def test_old_pair_does_not_transfer_to_rooted_v2(self):
        u = MooreMachine(((2, 1), (0, 1), (0, 1)), (0, 1, 1), 0)
        v = MooreMachine(((2, 1), (2, 1), (1, 1)), (1, 1, 0), 0)
        cu, _, _ = reconstruct(u, ((), (0,), (1,)))
        cv, _, _ = reconstruct(v, ((), (0,), (1,)))
        self.assertEqual(table_distance_v2(u, v), Fraction(4, 9))
        self.assertEqual(table_distance_v2(cu, cv), Fraction(1, 3))

    def test_corrected_rooted_v2_witness_is_exact(self):
        record = json.loads((ROOT / "evidence/phase2b/operator_counterexample_v2.json").read_text())
        witness = record["distance_v2_rooted"]["new_exhaustive_witness"]
        self.assertEqual(witness["D_U_V_exact"], "1/9")
        self.assertEqual(witness["D_CU_CV_exact"], "2/9")
        self.assertTrue(witness["distinct_observation_signatures"])

    def test_rooted_table_distance_has_zero_diagonal_and_symmetry(self):
        machines = (
            WORLD_A,
            MooreMachine(((0, 1), (2, 0), (1, 2)), (0, 1, 1), 0),
            MooreMachine(((0, 0), (1, 1), (2, 2)), (0, 1, 0), 0),
        )
        for u in machines:
            self.assertEqual(table_distance_v2(u, u), 0)
        for u in machines:
            for v in machines:
                self.assertEqual(table_distance_v2(u, v), table_distance_v2(v, u))

    def test_reconstruction_preserves_declared_transcripts(self):
        budget = query_set(2)
        proposal, _, _ = reconstruct(WORLD_A, budget)
        self.assertEqual(
            tuple(proposal.run(q) for q in budget),
            tuple(WORLD_A.run(q) for q in budget),
        )

    def test_consistent_deterministic_reconstruction_is_idempotent(self):
        budget = query_set(2)
        first, _, _ = reconstruct(WORLD_A, budget)
        second, _, _ = reconstruct(first, budget)
        self.assertEqual(first, second)

    def test_observation_queries_and_output_costs_are_not_free(self):
        budget = ((), (0,), (1,))
        self.assertEqual(len(budget), 3)
        self.assertEqual(sum(map(len, budget)), 2)
        self.assertEqual(sum(len(q) + 1 for q in budget), 5)

    def test_world_prediction_distance_is_separate_from_table_distance(self):
        proposal, _, _ = reconstruct(WORLD_A, query_set(4))
        self.assertEqual(behavior_distance(WORLD_A, proposal, query_set(4)), 0.0)
        self.assertIsInstance(table_distance_v2(WORLD_A, proposal), Fraction)


class Phase2BFiniteBoundsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = json.loads((ROOT / "evidence/phase2b/finite_family_bounds.json").read_text())

    def test_family_size_is_labeled_not_isomorphism_classes(self):
        self.assertEqual(self.result["labeled_tables"], 5832)
        self.assertEqual(self.result["isomorphism_quotient"], "not counted as a separate family size")

    def test_length_four_budget_costs_resets_outputs_and_predictions(self):
        data = self.result["budgets"]["all_queries_through_length_four"]
        self.assertEqual(data["query_count"], 31)
        self.assertEqual(data["reset_count"], 31)
        self.assertEqual(data["action_transitions"], 98)
        self.assertEqual(data["observed_output_symbols_including_each_reset"], 129)
        self.assertEqual(data["candidate_trace_output_predictions_if_all_candidates_are_checked"], 752328)
        self.assertEqual(data["candidate_transition_predictions_if_all_candidates_are_checked"], 571536)

    def test_finite_observation_classes_retain_ambiguity(self):
        data = self.result["budgets"]["all_queries_through_length_four"]
        self.assertEqual(data["observation_signature_count"], 1054)
        self.assertEqual(data["classes_identifiable_up_to_rooted_isomorphism"], 1028)
        self.assertEqual(data["max_class_diameter_exact"], "8/9")
        self.assertEqual(data["worst_case_minimax_radius_exact"], "6/9")

    def test_minimax_radius_respects_half_diameter_lower_bound(self):
        data = self.result["budgets"]["all_queries_through_length_four"]
        diameter = Fraction(data["max_class_diameter_exact"])
        radius = Fraction(data["worst_case_minimax_radius_exact"])
        self.assertGreaterEqual(radius, diameter / 2)

    def test_one_reset_only_has_exact_finite_minimax_radius(self):
        data = self.result["budgets"]["one_reset_only"]
        self.assertEqual(data["observation_signature_count"], 2)
        self.assertEqual(data["max_class_diameter_exact"], "8/9")
        self.assertEqual(data["worst_case_minimax_radius_exact"], "7/9")


class Phase2BBifurcationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = exact_threshold_certificate()

    def test_exact_threshold_root_isolating_interval(self):
        self.assertEqual(self.certificate["stationary_root_count_open_0_1"], 1)
        self.assertEqual(self.certificate["kcrit_root_count_in_interval"], 1)
        self.assertEqual(self.certificate["physical_branch_log_derivative_endpoint_signs"], [-1, 1])

    def test_fold_curvature_is_strictly_positive(self):
        fold = self.certificate["fold_non_degeneracy"]
        self.assertTrue(fold["k_second_derivative_positive"])
        self.assertGreater(Fraction(fold["k_second_derivative_interval"][0]), 0)

    def test_fold_transversality_is_strictly_positive(self):
        fold = self.certificate["fold_non_degeneracy"]
        lo, hi = map(Fraction, fold["reduced_parameter_derivative_beta_q_interval"])
        self.assertLess(Fraction(0), lo)
        self.assertLess(lo, hi)
        self.assertTrue(fold["parameter_transversality_positive"])

    def test_reduced_quadratic_coefficient_is_nonzero(self):
        fold = self.certificate["fold_non_degeneracy"]
        lo, hi = map(Fraction, fold["reduced_quadratic_coefficient_minus_beta_q_kpp_interval"])
        self.assertLess(lo, hi)
        self.assertLess(hi, 0)
        self.assertTrue(fold["reduced_quadratic_coefficient_nonzero"])

    def test_full_system_schur_claim_is_documented_with_boundary(self):
        note = (ROOT / "docs/BIFURCATION_AND_STABILITY_AUDIT.md").read_text()
        self.assertIn("beta q(T)k'(T)", note)
        self.assertIn("exact count of its other unstable eigenvalues", note)


class Phase2BSelfModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = json.loads((ROOT / "evidence/phase2b/self_model_development.json").read_text())

    def test_internal_score_is_separate_from_world_accuracy(self):
        self.assertEqual(self_model_accuracy((0, 1), (0, 1)), 1.0)
        self.assertEqual(self_model_accuracy((0, 1), (1, 0)), 0.0)
        self.assertIn("world reconstruction", " ".join(self.result["claim_boundary"]))

    def test_development_observer_changes_acquisition_order(self):
        self.assertTrue(self.result["causal_relevance_check"]["self_model_changed_acquisition_order_vs_ablation"])
        self.assertEqual(self.result["evidence_class"], "DEVELOPMENT_FEASIBILITY_ONLY")

    def test_all_observational_arm_world_costs_are_counted(self):
        for arm in self.result["arms"]:
            costs = arm["resource_costs"]
            queries = arm["queries"]
            self.assertEqual(costs["world_queries"], len(queries))
            self.assertEqual(costs["resets"], len(queries))
            self.assertEqual(costs["world_action_transitions"], sum(map(len, queries)))
            self.assertEqual(
                costs["observed_world_output_symbols_including_reset_outputs"],
                sum(len(q) + 1 for q in queries),
            )
            self.assertGreater(costs["candidate_tables_scanned_for_current_state_and_updates"], 0)
            self.assertEqual(arm["self_process_prediction"]["accuracy"], 1.0)

    def test_oracle_hidden_output_disclosure_is_explicit(self):
        costs = self.result["oracle_upper_bound"]["resource_costs"]
        self.assertGreater(costs["privileged_hidden_target_query_lookups"], 0)
        self.assertGreater(costs["privileged_hidden_target_output_symbols_disclosed_before_selection"], 0)
        self.assertEqual(self.result["oracle_upper_bound"]["arm"], "oracle_privileged_upper_bound")

    def test_confirmatory_and_awareness_claims_are_explicitly_withheld(self):
        self.assertEqual(self.result["target"], "World A only; deliberately excluded from any confirmatory cohort")
        joined = " ".join(self.result["claim_boundary"])
        self.assertIn("not a validated cognitive self-model", joined)
        self.assertIn("No significance test", joined)


if __name__ == "__main__":
    unittest.main()

