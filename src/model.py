"""Constant and time-varying input model from the foundational manuscript."""

from dataclasses import dataclass
from math import ceil, isfinite, sqrt
from typing import Callable, Iterable, Sequence

State3 = tuple[float, float, float]
Forcing = Callable[[float], float]


@dataclass(frozen=True)
class Parameters:
    a: float = 1.2
    b: float = 0.35
    c: float = 1.0
    d: float = 0.30
    e: float = 0.55
    f: float = 0.25
    g: float = 0.45
    T: float = 1.0

    def __post_init__(self) -> None:
        for name in ("a", "b", "c", "d", "e", "f", "g"):
            value = getattr(self, name)
            if not isfinite(value) or value <= 0:
                raise ValueError(f"{name} must be finite and strictly positive")
        if not isfinite(self.T) or self.T < 0:
            raise ValueError("T must be finite and nonnegative")


def rhs(state: Sequence[float], p: Parameters, T: float | None = None) -> State3:
    r, psi, gamma = state
    tech = p.T if T is None else T
    if not isfinite(tech) or tech < 0:
        raise ValueError("technology input must be finite and nonnegative")
    return (
        p.a * gamma * tech * (1.0 - r) - p.b * r,
        p.c * r * (1.0 - psi) - p.d * psi,
        p.e * psi + p.f * tech - p.g * gamma,
    )


def equilibrium_coefficients(p: Parameters, T: float | None = None) -> tuple[float, float, float]:
    """Return A,B,C for A R^2 + B R + C = 0 after exact elimination."""
    tech = p.T if T is None else T
    if not isfinite(tech) or tech < 0:
        raise ValueError("technology input must be finite and nonnegative")
    A = p.c * (p.g * p.b + p.a * tech * (p.e + p.f * tech))
    B = p.g * p.b * p.d - p.a * tech * (p.c * (p.e + p.f * tech) - p.d * p.f * tech)
    C = -p.a * p.f * tech * tech * p.d
    return A, B, C


def equilibrium(p: Parameters, T: float | None = None) -> State3:
    """Unique physical equilibrium for positive input; the zero-input limit is 0."""
    tech = p.T if T is None else T
    if not isfinite(tech) or tech < 0:
        raise ValueError("technology input must be finite and nonnegative")
    if tech == 0:
        return (0.0, 0.0, 0.0)
    A, B, C = equilibrium_coefficients(p, tech)
    disc = B * B - 4.0 * A * C
    if A <= 0.0 or C >= 0.0 or disc <= 0.0:
        raise ArithmeticError("physical-root hypotheses failed")
    root_disc = sqrt(disc)
    # This form avoids cancellation when B is nonnegative.
    r = -2.0 * C / (B + root_disc) if B >= 0.0 else (-B + root_disc) / (2.0 * A)
    psi = p.c * r / (p.c * r + p.d)
    gamma = (p.e * psi + p.f * tech) / p.g
    return (r, psi, gamma)


def residual(state: Sequence[float], p: Parameters, T: float | None = None) -> float:
    return max(abs(value) for value in rhs(state, p, T))


def jacobian(state: Sequence[float], p: Parameters, T: float | None = None) -> tuple[tuple[float, ...], ...]:
    r, psi, gamma = state
    tech = p.T if T is None else T
    return (
        (-p.a * tech * gamma - p.b, 0.0, p.a * tech * (1.0 - r)),
        (p.c * (1.0 - psi), -p.c * r - p.d, 0.0),
        (0.0, p.e, -p.g),
    )


def in_physical_domain(state: Sequence[float], tolerance: float = 0.0) -> bool:
    if len(state) != 3 or not all(isfinite(x) for x in state):
        return False
    r, psi, gamma = state
    return -tolerance <= r <= 1.0 + tolerance and -tolerance <= psi <= 1.0 + tolerance and gamma >= -tolerance


def euler_step(state: State3, t: float, h: float, p: Parameters, forcing: Forcing | None = None) -> State3:
    tech = p.T if forcing is None else forcing(t)
    deriv = rhs(state, p, tech)
    return tuple(x + h * dx for x, dx in zip(state, deriv))  # type: ignore[return-value]


def rk4_step(state: State3, t: float, h: float, p: Parameters, forcing: Forcing | None = None) -> State3:
    input_at = (lambda _t: p.T) if forcing is None else forcing
    k1 = rhs(state, p, input_at(t))
    x2 = tuple(x + 0.5 * h * dx for x, dx in zip(state, k1))
    k2 = rhs(x2, p, input_at(t + 0.5 * h))
    x3 = tuple(x + 0.5 * h * dx for x, dx in zip(state, k2))
    k3 = rhs(x3, p, input_at(t + 0.5 * h))
    x4 = tuple(x + h * dx for x, dx in zip(state, k3))
    k4 = rhs(x4, p, input_at(t + h))
    return tuple(x + (h / 6.0) * (u + 2.0 * v + 2.0 * w + z)
                 for x, u, v, w, z in zip(state, k1, k2, k3, k4))  # type: ignore[return-value]


def integrate(
    initial: Sequence[float],
    p: Parameters,
    duration: float,
    dt: float,
    forcing: Forcing | None = None,
    method: str = "rk4",
    *,
    t0: float = 0.0,
    check_domain: bool = True,
    return_history: bool = False,
) -> State3 | tuple[State3, list[tuple[float, State3]]]:
    """Fixed-step explicit Euler or classical RK4, with the final step adjusted."""
    state = tuple(float(x) for x in initial)
    if not in_physical_domain(state) or not isfinite(duration) or duration < 0:
        raise ValueError("initial state or duration is outside the admissible range")
    if not isfinite(dt) or dt <= 0 or not isfinite(t0):
        raise ValueError("dt must be positive and t0 finite")
    if method not in ("euler", "rk4"):
        raise ValueError("method must be 'euler' or 'rk4'")
    steps = 0 if duration == 0 else ceil(duration / dt)
    h = 0.0 if steps == 0 else duration / steps
    stepper = euler_step if method == "euler" else rk4_step
    history: list[tuple[float, State3]] = [(t0, state)]
    for i in range(steps):
        state = stepper(state, t0 + i * h, h, p, forcing)  # type: ignore[arg-type]
        if not all(isfinite(x) for x in state):
            raise ArithmeticError("integrator produced a non-finite state")
        if check_domain and not in_physical_domain(state, tolerance=1e-11):
            raise ArithmeticError("numerical step left the physical domain; refine dt")
        if return_history:
            history.append((t0 + (i + 1) * h, state))
    if return_history:
        return state, history
    return state
