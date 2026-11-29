"""Independent transcription of the attached Euler replay (including its assert gates).

Run normally and with Python -O/-OO to demonstrate why the historical PASS labels
must not be treated as executable verification under optimized interpretation.
"""

from __future__ import annotations

import json
import platform


def simulate(a=1.2, b=0.35, c=1.0, d=0.30, e=0.55, f=0.25, g=0.45,
             T=1.0, dt=0.01, steps=4000):
    r = psi = gamma = 0.01
    for _ in range(steps):
        dr = a * gamma * T * (1.0 - r) - b * r
        dpsi = c * r * (1.0 - psi) - d * psi
        dgamma = e * psi + f * T - g * gamma
        r += dt * dr
        psi += dt * dpsi
        gamma += dt * dgamma
    residual = max(
        abs(a * gamma * T * (1 - r) - b * r),
        abs(c * r * (1 - psi) - d * psi),
        abs(e * psi + f * T - g * gamma),
    )
    return r, psi, gamma, residual


def main():
    state = simulate()
    r, psi, gamma, residual = state
    grid = {(a, c): simulate(a=a, c=c) for a in (0.2, 1.2, 2.5)
            for c in (0.2, 1.0, 2.5)}
    grid_proxy = {f"a={a:g},c={c:g}": round(v[0] * v[1], 6)
                  for (a, c), v in grid.items()}
    low = grid[(0.2, 0.2)][0] * grid[(0.2, 0.2)][1]
    high = grid[(2.5, 2.5)][0] * grid[(2.5, 2.5)][1]
    closing_rate = -1.0 + 0.6 * 1.0
    retreat_rate = -0.5 + 0.6 * 1.0

    # These deliberately preserve the historical assert-based gate behavior.
    assert 0 < round(r, 6) < 1 and 0 < round(psi, 6) < 1 and residual < 1e-6
    assert low < 0.25 and high > 0.80 and high > low
    assert closing_rate < 0 and retreat_rate > 0

    record = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "assertions_active": __debug__,
        "state": list(state[:3]),
        "state_hex": [x.hex() for x in state[:3]],
        "rounded": [round(x, 6) for x in state[:3]],
        "proxy": r * psi,
        "proxy_rounded": round(r * psi, 6),
        "max_residual": residual,
        "grid_proxy_rounded": grid_proxy,
        "reported_gate_labels": ["PASS", "PASS", "PASS"],
        "interpretation": (
            "When assertions_active is false, Python removed all three assert gates; "
            "the PASS labels below are then unconditional output, not verification."
        ),
    }
    print(json.dumps(record, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
