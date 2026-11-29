"""Autonomous technology-feedback extension; this is a new candidate model."""

from dataclasses import dataclass
from math import ceil, isfinite
from typing import Sequence

State4 = tuple[float, float, float, float]


@dataclass(frozen=True)
class EndogenousParameters:
    a: float = 1.2
    b: float = 0.35
    c: float = 1.0
    d: float = 0.30
    e: float = 0.55
    f: float = 0.25
    g: float = 0.45
    alpha: float = 0.6
    beta: float = 0.35
    T_max: float = 1.0

    def __post_init__(self) -> None:
        for name in ("a", "b", "c", "d", "e", "f", "g", "alpha", "beta", "T_max"):
            value = getattr(self, name)
            if not isfinite(value) or value <= 0:
                raise ValueError(f"{name} must be finite and strictly positive")


def rhs(state: Sequence[float], p: EndogenousParameters, u: float = 0.0) -> State4:
    r, psi, gamma, tech = state
    if not isfinite(u) or u < 0:
        raise ValueError("external input u must be finite and nonnegative")
    return (
        p.a * gamma * tech * (1.0 - r) - p.b * r,
        p.c * r * (1.0 - psi) - p.d * psi,
        p.e * psi + p.f * tech - p.g * gamma,
        p.alpha * r * psi * (1.0 - tech / p.T_max) - p.beta * tech + u,
    )


def jacobian(state: Sequence[float], p: EndogenousParameters) -> tuple[tuple[float, ...], ...]:
    r, psi, gamma, tech = state
    return (
        (-p.a * gamma * tech - p.b, 0.0, p.a * tech * (1.0 - r), p.a * gamma * (1.0 - r)),
        (p.c * (1.0 - psi), -p.c * r - p.d, 0.0, 0.0),
        (0.0, p.e, -p.g, p.f),
        (p.alpha * psi * (1.0 - tech / p.T_max),
         p.alpha * r * (1.0 - tech / p.T_max),
         0.0,
         -p.alpha * r * psi / p.T_max - p.beta),
    )


def in_physical_domain(state: Sequence[float], p: EndogenousParameters, tolerance: float = 0.0) -> bool:
    if len(state) != 4 or not all(isfinite(x) for x in state):
        return False
    r, psi, gamma, tech = state
    return (
        -tolerance <= r <= 1.0 + tolerance
        and -tolerance <= psi <= 1.0 + tolerance
        and gamma >= -tolerance
        and -tolerance <= tech <= p.T_max + tolerance
    )


def validate_invariant_input_bound(p: EndogenousParameters, u_max: float) -> None:
    """Reject a claimed universal box invariant unless u(t) <= beta*T_max."""
    if not isfinite(u_max) or u_max < 0 or u_max > p.beta * p.T_max:
        raise ValueError("a uniform sufficient and boundary-necessary bound is 0 <= u <= beta*T_max")


def integrate(
    initial: Sequence[float],
    p: EndogenousParameters,
    duration: float,
    dt: float,
    u_forcing=None,
    *,
    check_domain: bool = True,
) -> State4:
    """Classical fixed-step RK4 for the four-state extension."""
    from math import isfinite

    state: State4 = tuple(float(x) for x in initial)  # type: ignore[assignment]
    if not in_physical_domain(state, p) or not isfinite(duration) or duration < 0:
        raise ValueError("initial state or duration is outside the admissible range")
    if not isfinite(dt) or dt <= 0:
        raise ValueError("dt must be finite and positive")
    steps = 0 if duration == 0 else ceil(duration / dt)
    h = 0.0 if steps == 0 else duration / steps
    input_at = (lambda _t: 0.0) if u_forcing is None else u_forcing
    for i in range(steps):
        t = i * h
        k1 = rhs(state, p, input_at(t))
        x2 = tuple(x + 0.5 * h * dx for x, dx in zip(state, k1))
        k2 = rhs(x2, p, input_at(t + 0.5 * h))
        x3 = tuple(x + 0.5 * h * dx for x, dx in zip(state, k2))
        k3 = rhs(x3, p, input_at(t + 0.5 * h))
        x4 = tuple(x + h * dx for x, dx in zip(state, k3))
        k4 = rhs(x4, p, input_at(t + h))
        state = tuple(x + (h / 6.0) * (u + 2.0 * v + 2.0 * w + z)
                      for x, u, v, w, z in zip(state, k1, k2, k3, k4))  # type: ignore[assignment]
        if not all(isfinite(x) for x in state):
            raise ArithmeticError("RK4 produced a non-finite state")
        if check_domain and not in_physical_domain(state, p, tolerance=1e-10):
            raise ArithmeticError("RK4 step left the physical domain; refine dt")
    return state
