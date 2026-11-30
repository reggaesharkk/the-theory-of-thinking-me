"""Three-state, two-action deterministic Moore-machine environment."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product, permutations
from fractions import Fraction
from math import log2
from typing import Iterable, Sequence


@dataclass(frozen=True)
class MooreMachine:
    transitions: tuple[tuple[int, int], ...]
    outputs: tuple[int, ...]
    initial_state: int = 0

    def __post_init__(self) -> None:
        n = len(self.transitions)
        if n < 1 or len(self.outputs) != n or not 0 <= self.initial_state < n:
            raise ValueError("machine dimensions or initial state are invalid")
        if any(len(row) != 2 or any(not 0 <= nxt < n for nxt in row) for row in self.transitions):
            raise ValueError("each state must have two transitions to valid states")
        if any(value not in (0, 1) for value in self.outputs):
            raise ValueError("outputs must be binary")

    @property
    def n_states(self) -> int:
        return len(self.transitions)

    def run(self, actions: Sequence[int], start_state: int | None = None) -> tuple[int, ...]:
        state = self.initial_state if start_state is None else start_state
        if not 0 <= state < self.n_states or any(a not in (0, 1) for a in actions):
            raise ValueError("invalid state or action sequence")
        observations = [self.outputs[state]]
        for action in actions:
            state = self.transitions[state][action]
            observations.append(self.outputs[state])
        return tuple(observations)

    def run_noisy(self, actions: Sequence[int], flip_probability: float, seed: int,
                  start_state: int | None = None) -> tuple[int, ...]:
        """Deterministic LCG noise replay; seed and noise rate are explicit inputs."""
        if not 0.0 <= flip_probability <= 1.0:
            raise ValueError("flip_probability must be in [0,1]")
        state = self.initial_state if start_state is None else start_state
        if not 0 <= state < self.n_states or any(action not in (0, 1) for action in actions):
            raise ValueError("invalid state or action sequence")
        observations = []
        rng_state = seed & 0xFFFFFFFF
        true_observations = self.run(actions, start_state)
        for value in true_observations:
            rng_state = (1664525 * rng_state + 1013904223) & 0xFFFFFFFF
            draw = rng_state / 4294967296.0
            observations.append(value ^ int(draw < flip_probability))
        return tuple(observations)

    def reachable(self, start_state: int | None = None) -> frozenset[int]:
        start = self.initial_state if start_state is None else start_state
        reached = {start}
        stack = [start]
        while stack:
            here = stack.pop()
            for nxt in self.transitions[here]:
                if nxt not in reached:
                    reached.add(nxt)
                    stack.append(nxt)
        return frozenset(reached)


# Compatibility alias for the Phase II v0.1 label. Outputs are attached to
# states, including the initial observation, so the machine is Moore, not Mealy.
MealyMachine = MooreMachine


# Fixed before any reconstruction analysis. It is a small, fully auditable target.
WORLD_A = MooreMachine(
    transitions=((1, 2), (2, 0), (0, 1)),
    outputs=(0, 1, 1),
    initial_state=0,
)

# Same reachable behavior as the variant below, despite a different unreachable rule.
UNREACHABLE_CONTROL_A = MooreMachine(((0, 0), (1, 1), (2, 2)), (0, 0, 1), 0)
UNREACHABLE_CONTROL_B = MooreMachine(((0, 0), (1, 1), (0, 1)), (0, 0, 1), 0)


def query_set(max_length: int) -> tuple[tuple[int, ...], ...]:
    if max_length < 0:
        raise ValueError("max_length must be nonnegative")
    return tuple(seq for n in range(max_length + 1) for seq in product((0, 1), repeat=n))


def all_three_state_candidates() -> Iterable[MooreMachine]:
    """Exhaustive canonical-label hypothesis class; reset state is label 0."""
    n = 3
    for flat_transitions in product(range(n), repeat=n * 2):
        transitions = tuple((flat_transitions[2 * i], flat_transitions[2 * i + 1]) for i in range(n))
        for outputs in product((0, 1), repeat=n):
            yield MooreMachine(transitions, tuple(outputs), 0)


def table_distance_v1(left: MooreMachine, right: MooreMachine) -> Fraction:
    """Historical v1 distance: all permutations plus a reset-mismatch penalty."""
    if left.n_states != right.n_states:
        raise ValueError("distance currently requires equal state counts")
    n = left.n_states
    best = n * 3 + 1
    denominator = n * 3 + 1  # output labels + two transition entries per state + initial label
    for perm in permutations(range(n)):
        # perm maps a left-state index to the corresponding right-state index.
        errors = sum(left.outputs[i] != right.outputs[perm[i]] for i in range(n))
        errors += sum(
            perm[left.transitions[i][action]] != right.transitions[perm[i]][action]
            for i in range(n)
            for action in (0, 1)
        )
        errors += perm[left.initial_state] != right.initial_state
        best = min(best, errors)
    return Fraction(best, denominator)


def table_distance_v2(left: MooreMachine, right: MooreMachine) -> Fraction:
    """Rooted v2 table distance, quotienting only by reset-preserving relabelings.

    The reset state is part of the observation convention, not a rule-table
    entry. It must map to the other machine's reset state and is not counted as
    a possible mismatch. The denominator is the 3n output/transition entries.
    """
    if left.n_states != right.n_states:
        raise ValueError("distance currently requires equal state counts")
    n = left.n_states
    best = n * 3
    for perm in permutations(range(n)):
        if perm[left.initial_state] != right.initial_state:
            continue
        errors = sum(left.outputs[i] != right.outputs[perm[i]] for i in range(n))
        errors += sum(
            perm[left.transitions[i][action]] != right.transitions[perm[i]][action]
            for i in range(n)
            for action in (0, 1)
        )
        best = min(best, errors)
    return Fraction(best, n * 3)


def behavior_distance(left: MooreMachine, right: MooreMachine, sequences: Sequence[Sequence[int]]) -> float:
    """Empirical predictive distance on a fixed evaluation set, not a proof of equivalence."""
    if not sequences:
        raise ValueError("evaluation sequence set must be nonempty")
    errors = total = 0
    for actions in sequences:
        x, y = left.run(actions), right.run(actions)
        errors += sum(a != b for a, b in zip(x, y))
        total += len(x)
    return errors / total


def consistent_candidates(
    target: MooreMachine,
    observations: Sequence[tuple[tuple[int, ...], tuple[int, ...]]],
    *,
    max_candidates: int | None = None,
) -> tuple[MooreMachine, ...]:
    """Return all hypotheses that reproduce the recorded reset experiments."""
    matches = []
    for count, candidate in enumerate(all_three_state_candidates(), start=1):
        if max_candidates is not None and count > max_candidates:
            break
        if all(candidate.run(actions) == result for actions, result in observations):
            matches.append(candidate)
    return tuple(matches)


def reconstruct(
    target: MooreMachine,
    actions_to_query: Sequence[Sequence[int]],
    *,
    max_candidates: int | None = None,
) -> tuple[MooreMachine, int, int]:
    """Query a world, exhaustively filter candidates, and return a canonical proposal."""
    observations = tuple((tuple(actions), target.run(actions)) for actions in actions_to_query)
    candidates = consistent_candidates(target, observations, max_candidates=max_candidates)
    if not candidates:
        raise RuntimeError("search budget found no consistent candidate")
    proposal = min((m for m in candidates), key=lambda m: (m.transitions, m.outputs, m.initial_state))
    return proposal, len(candidates), len(tuple(all_three_state_candidates()))


class FiniteStateObserver:
    """Small bounded system-identification observer; it does not model itself."""

    def __init__(self, *, max_queries: int = 64, max_transitions: int = 64,
                 max_candidate_evaluations: int = 64 * (3**6 * 2**3)):
        if min(max_queries, max_transitions, max_candidate_evaluations) < 1:
            raise ValueError("observer budgets must be positive")
        self.max_queries = max_queries
        self.max_transitions = max_transitions
        self.max_candidate_evaluations = max_candidate_evaluations
        self.query_count = 0
        self.transition_count = 0
        self.candidate_evaluations = 0
        self.search_complete = True
        self.observations: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
        self.hypotheses = tuple(all_three_state_candidates())

    def observe(self, world: MooreMachine, actions: Sequence[int]) -> tuple[int, ...]:
        """Query a reset action string, record its output trace, then filter hypotheses."""
        actions = tuple(actions)
        if self.query_count >= self.max_queries:
            raise RuntimeError("observer query budget exhausted")
        if self.transition_count + len(actions) > self.max_transitions:
            raise RuntimeError("observer transition budget exhausted")
        total_candidates = 3**6 * 2**3
        remaining = self.max_candidate_evaluations - self.candidate_evaluations
        scan_budget = min(total_candidates, remaining)
        if scan_budget <= 0:
            raise RuntimeError("observer candidate-evaluation budget exhausted")
        outputs = world.run(actions)
        self.observations.append((actions, outputs))
        self.query_count += 1
        self.transition_count += len(actions)
        self.hypotheses = consistent_candidates(
            world, self.observations, max_candidates=scan_budget
        )
        self.candidate_evaluations += scan_budget
        self.search_complete = scan_budget == total_candidates
        return outputs

    def predict(self, actions: Sequence[int]) -> tuple[tuple[int, ...], tuple[float, ...]]:
        """Return per-step majority and confidence over searched hypotheses.

        If ``search_complete`` is false, confidence is conditional on the scanned
        prefix of the hypothesis order and must not be read as a posterior claim.
        """
        if not self.hypotheses:
            raise RuntimeError("observer has no consistent candidate")
        traces = [hypothesis.run(actions) for hypothesis in self.hypotheses]
        prediction: list[int] = []
        confidence: list[float] = []
        for position in range(len(traces[0])):
            ones = sum(trace[position] for trace in traces)
            zeros = len(traces) - ones
            prediction.append(int(ones > zeros))
            confidence.append(max(ones, zeros) / len(traces))
        return tuple(prediction), tuple(confidence)

    def propose(self) -> MooreMachine:
        """Return the lexicographically first current candidate reconstruction."""
        if not self.hypotheses:
            raise RuntimeError("observer has no consistent candidate")
        return min(self.hypotheses, key=lambda m: (m.transitions, m.outputs, m.initial_state))


def normalized_information_gain(prior_count: int, consistent_count: int) -> float:
    """Entropy reduction for a declared uniform finite prior over the hypothesis class."""
    if not 1 <= consistent_count <= prior_count:
        raise ValueError("candidate counts must satisfy 1 <= posterior <= prior")
    return 1.0 - log2(consistent_count) / log2(prior_count) if prior_count > 1 else 1.0


def self_model_accuracy(predicted: Sequence[int], observed: Sequence[int]) -> float:
    """Independent observer-policy prediction score; it does not inspect the world."""
    if not predicted or len(predicted) != len(observed):
        raise ValueError("prediction and observation sequences must have equal nonzero length")
    if any(value not in (0, 1) for value in (*predicted, *observed)):
        raise ValueError("self-process probe outcomes must be binary")
    return sum(a == b for a, b in zip(predicted, observed)) / len(predicted)
