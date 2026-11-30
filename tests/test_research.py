import unittest
from math import exp, sin

from src.model import Parameters, equilibrium, integrate, residual, rhs
from src.endogenous import EndogenousParameters, in_physical_domain as in_domain4, rhs as rhs4, validate_invariant_input_bound
from artificial_world.machine import (
    WORLD_A,
    UNREACHABLE_CONTROL_A,
    UNREACHABLE_CONTROL_B,
    FiniteStateObserver,
    all_three_state_candidates,
    behavior_distance,
    table_distance_v2,
    normalized_information_gain,
    query_set,
    reconstruct,
    self_model_accuracy,
)


class ConstantInputTests(unittest.TestCase):
    def test_exactly_replayed_euler_values_round_to_historical_record(self):
        p = Parameters()
        terminal = integrate((0.01, 0.01, 0.01), p, 40.0, 0.01, method="euler")
        expected = (0.832932, 0.735200, 1.454134)
        for actual, reference in zip(terminal, expected):
            self.assertAlmostEqual(actual, reference, places=6)
        self.assertAlmostEqual(terminal[0] * terminal[1], 0.612372, places=6)
        self.assertLess(residual(terminal, p), 1e-6)

    def test_equilibrium_is_a_zero_of_the_original_vector_field(self):
        for a in (0.2, 1.2, 2.5):
            for c in (0.2, 1.0, 2.5):
                p = Parameters(a=a, c=c)
                state = equilibrium(p)
                self.assertLess(residual(state, p), 2e-15)
                self.assertGreater(state[0], 0.0)
                self.assertLess(state[0], 1.0)
                self.assertGreater(state[1], 0.0)
                self.assertLess(state[1], 1.0)
                self.assertGreater(state[2], 0.0)

    def test_zero_input_limit(self):
        p = Parameters(T=0.0)
        self.assertEqual(equilibrium(p), (0.0, 0.0, 0.0))
        state = integrate((0.7, 0.4, 2.0), p, 100.0, 0.02)
        self.assertLess(max(state), 1e-11)


class VariableInputTests(unittest.TestCase):
    def test_decay_input_drives_state_to_zero(self):
        p = Parameters()
        terminal = integrate((0.2, 0.1, 0.3), p, 500.0, 0.02,
                             forcing=lambda t: 0.5 * exp(-t / 20.0))
        self.assertLess(max(terminal), 1e-7)

    def test_bounded_periodic_input_keeps_state_in_domain(self):
        p = Parameters()
        _, history = integrate((0.1, 0.1, 0.1), p, 100.0, 0.01,
                               forcing=lambda t: 1.0 + 0.2 * sin(t),
                               return_history=True)
        self.assertTrue(all(0 <= s[0] <= 1 and 0 <= s[1] <= 1 and s[2] >= 0 for _, s in history))


class EndogenousTests(unittest.TestCase):
    def test_extinction_has_hurwitz_triangular_linearization(self):
        p = EndogenousParameters()
        j = rhs4((0.0, 0.0, 0.0, 0.0), p)
        self.assertEqual(j, (0.0, 0.0, 0.0, 0.0))
        # The analytic Jacobian is triangular after the variable ordering (R,Psi,Gamma,T).
        from src.endogenous import jacobian
        matrix = jacobian((0.0, 0.0, 0.0, 0.0), p)
        self.assertEqual(tuple(matrix[i][i] for i in range(4)), (-p.b, -p.d, -p.g, -p.beta))

    def test_external_input_box_bound(self):
        p = EndogenousParameters()
        validate_invariant_input_bound(p, p.beta * p.T_max)
        with self.assertRaises(ValueError):
            validate_invariant_input_bound(p, p.beta * p.T_max + 1e-8)
        self.assertTrue(in_domain4((0.0, 0.0, 0.0, p.T_max), p))


class ArtificialWorldTests(unittest.TestCase):
    def test_world_is_finite_and_candidate_budget_is_exact(self):
        candidates = tuple(all_three_state_candidates())
        self.assertEqual(len(candidates), 3**6 * 2**3)
        self.assertEqual(WORLD_A.reachable(), frozenset((0, 1, 2)))

    def test_full_query_set_reconstructs_world_up_to_state_renaming(self):
        queries = query_set(4)
        proposal, n_consistent, n_searched = reconstruct(WORLD_A, queries)
        self.assertEqual(n_searched, 3**6 * 2**3)
        self.assertGreaterEqual(n_consistent, 1)
        self.assertEqual(table_distance_v2(WORLD_A, proposal), 0)
        self.assertEqual(behavior_distance(WORLD_A, proposal, query_set(6)), 0.0)

    def test_self_model_score_is_independent_of_world_reconstruction(self):
        good = self_model_accuracy((0, 1, 0, 1), (0, 1, 0, 1))
        poor = self_model_accuracy((0, 1, 0, 1), (1, 1, 0, 0))
        self.assertEqual(good, 1.0)
        self.assertEqual(poor, 0.5)
        self.assertEqual(table_distance_v2(WORLD_A, WORLD_A), 0)

    def test_information_score_is_entropy_reduction_not_reconstruction_score(self):
        self.assertEqual(normalized_information_gain(5832, 5832), 0.0)
        self.assertEqual(normalized_information_gain(5832, 1), 1.0)
        self.assertGreater(normalized_information_gain(5832, 2), 0.0)

    def test_nonidentifiable_unreachable_rules(self):
        queries = query_set(6)
        self.assertEqual(behavior_distance(UNREACHABLE_CONTROL_A, UNREACHABLE_CONTROL_B, queries), 0.0)
        self.assertGreater(table_distance_v2(UNREACHABLE_CONTROL_A, UNREACHABLE_CONTROL_B), 0)

    def test_noise_replay_is_seeded(self):
        first = WORLD_A.run_noisy((0, 1, 0, 1), 0.25, seed=20261129)
        second = WORLD_A.run_noisy((0, 1, 0, 1), 0.25, seed=20261129)
        self.assertEqual(first, second)

    def test_bounded_observer_updates_candidates_and_predicts_with_confidence(self):
        observer = FiniteStateObserver(max_queries=2, max_transitions=4,
                                       max_candidate_evaluations=2 * 5832)
        observed = observer.observe(WORLD_A, ())
        prediction, confidence = observer.predict((0, 1))
        self.assertEqual(observed, (0,))
        self.assertEqual(observer.query_count, 1)
        self.assertEqual(observer.candidate_evaluations, 5832)
        self.assertTrue(1 <= len(observer.hypotheses) <= 5832)
        self.assertEqual(len(prediction), 3)
        self.assertEqual(len(confidence), 3)
        self.assertTrue(all(0.5 <= value <= 1.0 for value in confidence))
        self.assertEqual(observer.propose().n_states, 3)

    def test_bounded_observer_rejects_budget_overrun(self):
        observer = FiniteStateObserver(max_queries=1, max_transitions=1,
                                       max_candidate_evaluations=5832)
        with self.assertRaises(RuntimeError):
            observer.observe(WORLD_A, (0, 1))


if __name__ == "__main__":
    unittest.main()
