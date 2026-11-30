"""Development-only model of an observer's query policy and bounded memory state."""

from __future__ import annotations

from dataclasses import dataclass
from math import log2
from typing import Literal, Sequence

from artificial_world.machine import MooreMachine, all_three_state_candidates, query_set

Mode = Literal["self_model", "ablation", "sham"]
Observation = tuple[tuple[int, ...], tuple[int, ...]]


@dataclass(frozen=True)
class QueryForecast:
    query: tuple[int, ...]
    predicted_eviction_count: int
    predicted_retained_queries: tuple[tuple[int, ...], ...]
    candidate_count_by_output: tuple[tuple[tuple[int, ...], int], ...]
    active_expected_entropy: float
    memory_expected_entropy: float
    information_gain: float


class DevelopmentSelfModelingObserver:
    """Budgeted finite observer with a predictive model of its own memory update.

    The self model influences acquisition only in self_model mode. The ablation computes
    identical forecasts but selects by ordinary expected information gain. The sham attaches
    the next lexical query's forecast to the current query before selecting.
    """

    def __init__(
        self,
        *,
        memory_capacity: int = 3,
        max_queries: int = 6,
        max_transitions: int = 18,
        max_candidate_tables: int = 5832,
        query_max_length: int = 3,
    ) -> None:
        if min(memory_capacity, max_queries, max_transitions, max_candidate_tables) < 1:
            raise ValueError("observer budgets must be positive")
        self.family = tuple(all_three_state_candidates())
        if max_candidate_tables != len(self.family):
            raise ValueError("development observer uses the complete 5,832-table family")
        self.memory_capacity = memory_capacity
        self.max_queries = max_queries
        self.max_transitions = max_transitions
        self.max_candidate_tables = max_candidate_tables
        self.query_pool = tuple(q for q in query_set(query_max_length) if q)
        self.memory: list[Observation] = []
        self.used_queries: set[tuple[int, ...]] = set()
        self.world_outputs: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
        self.log: list[dict[str, object]] = []
        self.action_transitions = 0
        self.world_output_symbols = 0
        self.resets = 0
        self.candidate_tables_scanned = 0
        self.candidate_trace_simulations = 0
        self.candidate_output_symbol_predictions = 0
        self.candidate_transition_simulations = 0
        self.policy_trace_simulations = 0
        self.policy_output_symbol_predictions = 0
        self.policy_transition_predictions = 0
        self.self_model_policy_probes = 0
        self.query_candidates_scored = 0
        self.forecast_candidate_tables_scanned = 0
        self.forecast_trace_simulations = 0
        self.forecast_filter_comparisons = 0
        self.forecast_output_symbol_predictions = 0
        self.forecast_transition_simulations = 0
        self.buffer_writes = 0
        self.buffer_evictions = 0

    def _filter(self, records: Sequence[Observation], *, forecast: bool = False) -> tuple[MooreMachine, ...]:
        found: list[MooreMachine] = []
        if forecast:
            self.forecast_candidate_tables_scanned += len(self.family)
        else:
            self.candidate_tables_scanned += len(self.family)
        for candidate in self.family:
            matches = True
            for actions, expected in records:
                if forecast:
                    self.forecast_filter_comparisons += 1
                    self.forecast_trace_simulations += 1
                    self.forecast_output_symbol_predictions += len(actions) + 1
                    self.forecast_transition_simulations += len(actions)
                else:
                    self.candidate_trace_simulations += 1
                    self.candidate_output_symbol_predictions += len(actions) + 1
                    self.candidate_transition_simulations += len(actions)
                if candidate.run(actions) != expected:
                    matches = False
                    break
            if matches:
                found.append(candidate)
        return tuple(found)

    def _hypotheses(self) -> tuple[MooreMachine, ...]:
        return self._filter(self.memory)

    def _forecast(self, query: tuple[int, ...], hypotheses: tuple[MooreMachine, ...]) -> QueryForecast:
        buckets: dict[tuple[int, ...], int] = {}
        for candidate in hypotheses:
            trace = candidate.run(query)
            buckets[trace] = buckets.get(trace, 0) + 1
            self.policy_trace_simulations += 1
            self.policy_output_symbol_predictions += len(trace)
            self.policy_transition_predictions += len(query)

        current_entropy = log2(len(hypotheses))
        active_expected = 0.0
        memory_expected = 0.0
        predicted_counts: list[tuple[tuple[int, ...], int]] = []
        evictions = int(len(self.memory) >= self.memory_capacity)
        prospective_queries = [q for q, _ in self.memory] + [query]
        if evictions:
            prospective_queries = prospective_queries[-self.memory_capacity:]
        for trace, count in sorted(buckets.items()):
            probability = count / len(hypotheses)
            active_expected += probability * log2(count)
            future_records = [*self.memory, (query, trace)]
            if evictions:
                future_records = future_records[-self.memory_capacity:]
            after = self._filter(future_records, forecast=True)
            if not after:
                raise RuntimeError("a forecasted observation lost its consistent target")
            predicted_counts.append((trace, len(after)))
            memory_expected += probability * log2(len(after))

        self.self_model_policy_probes += 1
        return QueryForecast(
            query=query,
            predicted_eviction_count=evictions,
            predicted_retained_queries=tuple(prospective_queries),
            candidate_count_by_output=tuple(predicted_counts),
            active_expected_entropy=active_expected,
            memory_expected_entropy=memory_expected,
            information_gain=current_entropy - active_expected,
        )

    def choose_query(self, mode: Mode = "self_model") -> QueryForecast:
        if len(self.used_queries) >= self.max_queries:
            raise RuntimeError("observer query budget exhausted")
        if mode not in ("self_model", "ablation", "sham"):
            raise ValueError("unknown development observer mode")
        hypotheses = self._hypotheses()
        choices = [
            q for q in self.query_pool
            if q not in self.used_queries
            and self.action_transitions + len(q) <= self.max_transitions
        ]
        if not choices:
            raise RuntimeError("observer has no query within the transition budget")
        forecasts = [self._forecast(q, hypotheses) for q in choices]
        self.query_candidates_scored += len(choices)
        by_query = {forecast.query: forecast for forecast in forecasts}
        if mode == "self_model":
            score = lambda f: -f.memory_expected_entropy
        elif mode == "ablation":
            score = lambda f: f.information_gain
        else:
            ordered = sorted(choices)
            wrong_forecast = {
                q: by_query[ordered[(i + 1) % len(ordered)]].memory_expected_entropy
                for i, q in enumerate(ordered)
            }
            score = lambda f: -wrong_forecast[f.query]
        return sorted(
            forecasts,
            key=lambda f: (-score(f), len(f.query), f.query),
        )[0]

    def acquire(
        self,
        world: MooreMachine,
        forecast: QueryForecast,
        *,
        mode: Mode,
    ) -> tuple[int, ...]:
        query = forecast.query
        if query in self.used_queries:
            raise ValueError("query has already been used")
        if len(self.used_queries) >= self.max_queries:
            raise RuntimeError("observer query budget exhausted")
        output = world.run(query)
        before_queries = tuple(q for q, _ in self.memory)
        record = (query, output)
        next_memory = [*self.memory, record]
        if len(next_memory) > self.memory_capacity:
            next_memory = next_memory[-self.memory_capacity:]
        actual_candidate_count = len(self._filter(next_memory))
        predicted_count = dict(forecast.candidate_count_by_output).get(output)
        if predicted_count is None:
            raise RuntimeError("observed trace was absent from the self-model forecast")
        self.memory = next_memory
        self.used_queries.add(query)
        self.world_outputs.append((query, output))
        self.action_transitions += len(query)
        self.world_output_symbols += len(output)
        self.resets += 1
        self.buffer_writes += 1
        self.buffer_evictions += forecast.predicted_eviction_count
        self.log.append({
            "mode": mode,
            "predicted_next_query": list(query),
            "actual_query": list(query),
            "buffer_before": [list(q) for q in before_queries],
            "predicted_eviction_count": forecast.predicted_eviction_count,
            "predicted_retained_queries": [list(q) for q in forecast.predicted_retained_queries],
            "observed_output_trace": list(output),
            "predicted_candidate_count_after_memory_update": predicted_count,
            "actual_candidate_count_after_memory_update": actual_candidate_count,
            "internal_candidate_count_prediction_correct": predicted_count == actual_candidate_count,
            "active_expected_entropy": forecast.active_expected_entropy,
            "memory_expected_entropy": forecast.memory_expected_entropy,
            "information_gain": forecast.information_gain,
        })
        return output

    def propose(self) -> MooreMachine:
        hypotheses = self._hypotheses()
        if not hypotheses:
            raise RuntimeError("observer has no consistent candidate")
        return min(hypotheses, key=lambda m: (m.transitions, m.outputs, m.initial_state))


def oracle_query(
    world: MooreMachine,
    hypotheses: Sequence[MooreMachine],
    available: Sequence[tuple[int, ...]],
) -> tuple[int, ...]:
    """Privileged upper-bound choice; target outputs are explicitly disclosed and counted."""
    scored: list[tuple[int, int, tuple[int, ...]]] = []
    for query in available:
        actual_trace = world.run(query)
        counts: dict[tuple[int, ...], int] = {}
        for candidate in hypotheses:
            trace = candidate.run(query)
            counts[trace] = counts.get(trace, 0) + 1
        scored.append((counts[actual_trace], len(query), query))
    return min(scored)[2]
