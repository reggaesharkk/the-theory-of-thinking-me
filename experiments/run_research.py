"""Independent Euler/RK4 replay and bounded scenario harness."""

from __future__ import annotations

import csv
import json
import math
import os
import platform
import random
import sys
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np
import sympy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from artificial_world.machine import (  # noqa: E402
    WORLD_A, behavior_distance, table_distance_v2, normalized_information_gain,
    query_set, reconstruct, self_model_accuracy,
)
from experiments.threshold_analysis import (  # noqa: E402
    bisect_monotone, branch_record, exact_threshold_certificate, k_of_T,
)
from src.endogenous import EndogenousParameters, integrate as integrate4  # noqa: E402
from src.model import Parameters, equilibrium, integrate, jacobian, residual, rhs  # noqa: E402


OUT = Path(os.environ.get("THEORY_OF_ME_EVIDENCE_DIR", ROOT / "evidence")).resolve()
PLOTS = OUT / "plots"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def historical_euler(a=1.2, b=0.35, c=1.0, d=0.30, e=0.55, f=0.25, g=0.45,
                     T=1.0, dt=0.01, steps=4000, initial=(0.01, 0.01, 0.01)):
    """Same explicit-Euler update order as the supplied Python script."""
    R, Psi, Gamma = initial
    for _ in range(steps):
        dR = a * Gamma * T * (1.0 - R) - b * R
        dPsi = c * R * (1.0 - Psi) - d * Psi
        dGamma = e * Psi + f * T - g * Gamma
        R += dt * dR
        Psi += dt * dPsi
        Gamma += dt * dGamma
    state = (R, Psi, Gamma)
    res = max(abs(x) for x in rhs(state, Parameters(a=a, b=b, c=c, d=d, e=e, f=f, g=g, T=T)))
    return state, res


def decimal_historical_euler(precision: int) -> tuple[Decimal, Decimal, Decimal]:
    """Same 4000 Euler updates using exact decimal inputs at chosen precision."""
    with localcontext() as context:
        context.prec = precision
        a, b, c, d = map(Decimal, ("1.2", "0.35", "1.0", "0.30"))
        e, f, g, tech, dt = map(Decimal, ("0.55", "0.25", "0.45", "1.0", "0.01"))
        r = psi = gamma = Decimal("0.01")
        for _ in range(4000):
            dr = a * gamma * tech * (1 - r) - b * r
            dpsi = c * r * (1 - psi) - d * psi
            dgamma = e * psi + f * tech - g * gamma
            r += dt * dr
            psi += dt * dpsi
            gamma += dt * dgamma
        return r, psi, gamma


def svg_line_chart(path: Path, title: str, x_label: str, y_label: str,
                   series: list[tuple[str, list[tuple[float, float]], str]],
                   x_bounds: tuple[float, float], y_bounds: tuple[float, float],
                   *, width: int = 920, height: int = 520, y_log: bool = False) -> None:
    """Small dependency-free SVG plotter for already verified series."""
    from html import escape

    left, right, top, bottom = 78, width - 26, 48, height - 84
    xlo, xhi = x_bounds
    ylo, yhi = y_bounds
    if y_log:
        ylo, yhi = math.log10(ylo), math.log10(yhi)

    def sx(x):
        return left + (x - xlo) * (right - left) / (xhi - xlo)

    def sy(y):
        yy = math.log10(y) if y_log else y
        return bottom - (yy - ylo) * (bottom - top) / (yhi - ylo)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="white"/>',
             f'<text x="{width/2}" y="25" text-anchor="middle" font-family="Arial" font-size="18" font-weight="bold">{escape(title)}</text>']
    # Six light grid lines with plain numeric labels.
    for i in range(6):
        frac = i / 5.0
        gx = left + frac * (right - left)
        gy = top + frac * (bottom - top)
        xv = xlo + frac * (xhi - xlo)
        yv = yhi - frac * (yhi - ylo)
        ytick = 10 ** yv if y_log else yv
        parts.append(f'<line x1="{gx:.2f}" y1="{top}" x2="{gx:.2f}" y2="{bottom}" stroke="#e5e7eb"/>')
        parts.append(f'<line x1="{left}" y1="{gy:.2f}" x2="{right}" y2="{gy:.2f}" stroke="#e5e7eb"/>')
        parts.append(f'<text x="{gx:.2f}" y="{bottom+20}" text-anchor="middle" font-family="Arial" font-size="11">{xv:.3g}</text>')
        parts.append(f'<text x="{left-10}" y="{gy+4:.2f}" text-anchor="end" font-family="Arial" font-size="11">{ytick:.3g}</text>')
    parts.append(f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#111827"/>')
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#111827"/>')
    parts.append(f'<text x="{(left+right)/2}" y="{height-22}" text-anchor="middle" font-family="Arial" font-size="13">{escape(x_label)}</text>')
    parts.append(f'<text x="20" y="{(top+bottom)/2}" transform="rotate(-90 20 {(top+bottom)/2})" text-anchor="middle" font-family="Arial" font-size="13">{escape(y_label)}</text>')
    for i, (label, points, color) in enumerate(series):
        visible = [(x, y) for x, y in points if xlo <= x <= xhi and (y > 0 if y_log else ylo <= y <= yhi)]
        coords = " ".join(f"{sx(x):.2f},{sy(y):.2f}" for x, y in visible)
        dash = ' stroke-dasharray="6,4"' if "lower" in label.lower() else ""
        parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="2"{dash} points="{coords}"/>')
        ly = top + 17 * i
        parts.append(f'<line x1="{right-190}" y1="{ly}" x2="{right-168}" y2="{ly}" stroke="{color}" stroke-width="3"{dash}/>')
        parts.append(f'<text x="{right-162}" y="{ly+4}" font-family="Arial" font-size="11">{escape(label)}</text>')
    parts.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts), encoding="utf-8")


def write_trajectory_plot(p: Parameters):
    _last, history = integrate((0.01, 0.01, 0.01), p, 40.0, 0.01, method="rk4", return_history=True)
    rows = history[::50]
    csv_path = OUT / "trajectory_samples.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("t", "R", "Psi", "Gamma"))
        for t, state in rows:
            writer.writerow((f"{t:.8f}", *(f"{x:.17g}" for x in state)))
    series = []
    for name, i, color in (("R", 0, "#2563eb"), ("Psi", 1, "#16a34a"), ("Gamma", 2, "#ea580c")):
        series.append((name, [(t, state[i]) for t, state in rows], color))
    svg_line_chart(PLOTS / "constant_input_trajectories.svg", "Constant-input ODE trajectories (RK4; dt=0.01)",
                   "time", "state value", series, (0.0, 40.0), (0.0, 1.6))
    return history


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PLOTS.mkdir(parents=True, exist_ok=True)
    base = Parameters()
    state_euler, res_euler = historical_euler()
    equilibrium_base = equilibrium(base)
    grid = []
    for a in (0.2, 1.2, 2.5):
        for c in (0.2, 1.0, 2.5):
            params = Parameters(a=a, c=c)
            state, residual_value = historical_euler(a=a, c=c)
            eq = equilibrium(params)
            grid.append({
                "a": a, "c": c,
                "R_rounded": round(state[0], 6), "Psi_rounded": round(state[1], 6),
                "Gamma_rounded": round(state[2], 6), "R_Psi_rounded": round(state[0] * state[1], 6),
                "max_residual_t40": residual_value,
                "equilibrium_error_inf_t40": max(abs(x-y) for x, y in zip(state, eq)),
                "equilibrium": list(eq),
            })

    # Weak coupling deliberately exposes that the old t=40 terminal is not equilibrated.
    weak_p = Parameters(a=0.2, c=0.2)
    weak_state, weak_res = historical_euler(a=0.2, c=0.2)
    weak_eq = equilibrium(weak_p)
    # Step changes are integrated on either side of their known breakpoints.
    initial = (0.01, 0.01, 0.01)
    step_mid = integrate(initial, base, 10.0, 0.01, method="rk4")
    step_end = integrate(step_mid, base, 140.0, 0.01, forcing=lambda _t: 0.4, method="rk4", t0=10.0)
    loss_start = integrate(initial, base, 40.0, 0.01, method="rk4")
    loss_mid = integrate(loss_start, base, 20.0, 0.01, forcing=lambda _t: 0.0, method="rk4", t0=40.0)
    loss_end = integrate(loss_mid, base, 140.0, 0.01, method="rk4", forcing=lambda _t: 1.0, t0=60.0)
    ramp = integrate(initial, base, 150.0, 0.01,
                     forcing=lambda t: min(1.0, max(0.0, t / 20.0)), method="rk4")
    decay = integrate(initial, base, 500.0, 0.02,
                      forcing=lambda t: 0.8 * math.exp(-t / 10.0), method="rk4")
    periodic_final, periodic_hist = integrate(
        initial, base, 300.0, 0.01,
        forcing=lambda t: 0.5 + 0.3 * math.sin(2.0 * math.pi * t / 20.0),
        method="rk4", return_history=True,
    )
    seeded_rng = random.Random(20261129)
    seeded_initial = (seeded_rng.random(), seeded_rng.random(), 2.0 * seeded_rng.random())
    seeded_final = integrate(seeded_initial, base, 150.0, 0.01, method="rk4")
    near_zero = integrate((1e-9, 1e-9, 1e-9), base, 150.0, 0.01, method="rk4")

    refinement = []
    for step in (0.1, 0.05, 0.025, 0.0125):
        final = integrate(initial, base, 40.0, step, method="rk4")
        refinement.append({"dt": step, "terminal": list(final),
                           "error_to_equilibrium_inf": max(abs(x-y) for x, y in zip(final, equilibrium_base)),
                           "residual": residual(final, base)})

    # The original linearization is independently compared with a centered finite-difference Jacobian.
    eq = equilibrium_base
    analytical = np.asarray(jacobian(eq, base))
    eps = 1e-6
    finite_difference = np.zeros((3, 3))
    for col in range(3):
        plus, minus = list(eq), list(eq)
        plus[col] += eps
        minus[col] -= eps
        fp, fm = rhs(plus, base), rhs(minus, base)
        for row in range(3):
            finite_difference[row, col] = (fp[row] - fm[row]) / (2 * eps)
    jacobian_error = float(np.max(np.abs(analytical - finite_difference)))
    eigenvalues3 = np.linalg.eigvals(analytical)

    # Endogenous feedback samples and an exploratory one-dimensional basin section.
    beta = 0.35
    threshold = exact_threshold_certificate()
    kcrit = 1.3404815423632166
    tcrit = 0.2290853819477238
    branch_k = [kcrit + 0.02 + i * (2.5 - kcrit - 0.02) / 35 for i in range(36)]
    low_branch, high_branch = [], []
    for kval in branch_k:
        tl = bisect_monotone(lambda t: k_of_T(t, base), kval, 1e-8, tcrit, increasing=False)
        th = bisect_monotone(lambda t: k_of_T(t, base), kval, tcrit, 1.0 - 1e-8, increasing=True)
        low_branch.append((kval, tl))
        high_branch.append((kval, th))
    lower_branch = [(kcrit, tcrit), *low_branch]
    upper_branch = [(kcrit, tcrit), *high_branch]
    svg_line_chart(PLOTS / "endogenous_equilibrium_branches.svg", "Positive equilibria and scalar fold of the endogenous model",
                   "gain ratio k = alpha/beta", "equilibrium technology T*",
                   [("lower branch (positive dominant eigenvalue by Schur sign)", lower_branch, "#dc2626"),
                    ("upper branch (Hurwitz by Schur criterion)", upper_branch, "#2563eb")],
                   (kcrit, 2.5), (0.0, 1.0))
    branch_at_15 = [branch_record(t, 1.5, base, beta)
                    for t in (0.16201655329454903, 0.3327946615235934)]
    endogenous_samples = []
    for kval, start in ((1.2, (0.9, 0.9, 2.0, 0.9)),
                        (1.5, (1e-5, 1e-5, 1e-5, 1e-5)),
                        (1.5, (0.8, 0.8, 1.8, 0.8))):
        p4 = EndogenousParameters(alpha=beta * kval, beta=beta)
        final = integrate4(start, p4, 250.0, 0.05)
        endogenous_samples.append({"k": kval, "initial": list(start), "final": list(final)})

    # A finite-time bisection section: this brackets a tested ray, not the full basin boundary.
    upper_branch = (0.5231960007612314, 0.6355667426438152, 0.9616897196333262, 0.3327946615235934)
    p15 = EndogenousParameters(alpha=beta * 1.5, beta=beta)
    section_lo, section_hi = 0.0, 1.0
    for _ in range(20):
        scale = (section_lo + section_hi) / 2.0
        initial_ray = tuple(scale * x for x in upper_branch)
        endpoint = integrate4(initial_ray, p15, 250.0, 0.05)
        if endpoint[3] > 0.1:
            section_hi = scale
        else:
            section_lo = scale

    # Artificial-world budget curve and repeated reconstruction.
    all_queries = query_set(4)
    reconstruction_curve = []
    for count in (1, 3, 7, 15, 31):
        candidate, consistent, searched = reconstruct(WORLD_A, all_queries[:count])
        reconstruction_curve.append({
            "query_count": count, "action_count": sum(map(len, all_queries[:count])),
            "consistent_candidates": consistent, "searched_candidates": searched,
            "gamma_w": normalized_information_gain(3**6 * 2**3, consistent),
            "rule_table_error": float(table_distance_v2(WORLD_A, candidate)),
            "rule_table_error_exact": str(table_distance_v2(WORLD_A, candidate)),
            "heldout_behavior_error": behavior_distance(WORLD_A, candidate, query_set(6)),
        })
    recursive = {"6_queries": [], "31_queries": []}
    for label, count in (("6_queries", 6), ("31_queries", 31)):
        current = WORLD_A
        prev = current
        for generation in range(8):
            recursive[label].append({
                "generation": generation,
                "fidelity_to_original": 1.0 - float(table_distance_v2(WORLD_A, current)),
                "consecutive_error": float(table_distance_v2(prev, current)) if generation else 0.0,
            })
            proposal, _consistent, _searched = reconstruct(current, all_queries[:count])
            prev, current = current, proposal
    svg_line_chart(PLOTS / "reconstruction_error_by_budget.svg", "Finite-state reconstruction error by query budget",
                   "reset query sequences", "normalized error", [
                       ("rooted rule-table error", [(x["query_count"], x["rule_table_error"]) for x in reconstruction_curve], "#dc2626"),
                       ("held-out behavior error", [(x["query_count"], x["heldout_behavior_error"]) for x in reconstruction_curve], "#2563eb"),
                   ], (0.0, 31.0), (0.0, 1.0))
    recursive_series = []
    for label, color in (("6_queries", "#dc2626"), ("31_queries", "#2563eb")):
        recursive_series.append((label, [(x["generation"], x["fidelity_to_original"]) for x in recursive[label]], color))
    svg_line_chart(PLOTS / "recursive_generation_fidelity.svg", "Repeated reconstruction: fidelity to original target",
                   "generation n", "1 - rooted table distance to U0", recursive_series, (0.0, 7.0), (0.0, 1.0))

    history = write_trajectory_plot(base)
    periodic_late = [state for time, state in periodic_hist if time >= 200.0]
    periodic_amplitudes = [max(s[i] for s in periodic_late) - min(s[i] for s in periodic_late) for i in range(3)]
    decimal50 = decimal_historical_euler(50)
    decimal80 = decimal_historical_euler(80)
    with localcontext() as decimal_context:
        decimal_context.prec = 100
        decimal50_to_80 = [str(abs(x - y)) for x, y in zip(decimal50, decimal80)]
        binary64_minus_decimal80 = [
            str(Decimal.from_float(x) - y) for x, y in zip(state_euler, decimal80)
        ]
    result = {
        "evidence_class": ["NUMERICALLY_REPRODUCED", "EXACT_ARITHMETIC_VERIFIED", "EXPLORATORY"],
        "environment": {
            "python": platform.python_version(), "implementation": platform.python_implementation(),
            "machine": platform.machine(), "platform": platform.platform(),
            "numpy": np.__version__, "sympy": sympy.__version__, "random_seed": 20261129,
        },
        "historical_euler_t40": {
            "state": list(state_euler), "state_hex": [x.hex() for x in state_euler],
            "rounded": [round(x, 6) for x in state_euler],
            "product": state_euler[0] * state_euler[1],
            "product_rounded": round(state_euler[0] * state_euler[1], 6),
            "residual": res_euler,
            "analytic_equilibrium": list(equilibrium_base),
            "equilibrium_error_inf": max(abs(x-y) for x, y in zip(state_euler, equilibrium_base)),
        },
        "precision_sensitivity": {
            "decimal_input_semantics": "exact base-10 decimal coefficient and timestep literals",
            "decimal_50_state": [str(x) for x in decimal50],
            "decimal_80_state": [str(x) for x in decimal80],
            "decimal_50_to_80_abs_difference": decimal50_to_80,
            "binary64_minus_decimal_80": binary64_minus_decimal80,
            "binary64_hex": [x.hex() for x in state_euler],
        },
        "historical_grid": grid,
        "weak_coupling_a0_2_c0_2_t40": {
            "state": list(weak_state), "residual": weak_res, "equilibrium": list(weak_eq),
            "error_inf": max(abs(x-y) for x, y in zip(weak_state, weak_eq)),
        },
        "rk4_refinement_t40": refinement,
        "forcing_scenarios": {
            "step_1_to_0_4_at_t10_final": list(step_end),
            "step_target_equilibrium": list(equilibrium(base, 0.4)),
            "step_final_error_inf": max(abs(x-y) for x, y in zip(step_end, equilibrium(base, 0.4))),
            "ramp_0_to_1_by_t20_final": list(ramp),
            "ramp_final_error_inf": max(abs(x-y) for x, y in zip(ramp, equilibrium_base)),
            "exponential_decay_final": list(decay),
            "periodic_final": list(periodic_final),
            "periodic_late_amplitude": periodic_amplitudes,
            "temporary_loss_recovery_final": list(loss_end),
            "temporary_loss_final_error_inf": max(abs(x-y) for x, y in zip(loss_end, equilibrium_base)),
            "seeded_initial": list(seeded_initial), "seeded_final": list(seeded_final),
            "near_extinction_initial": [1e-9, 1e-9, 1e-9], "near_extinction_final": list(near_zero),
        },
        "jacobian_check": {
            "finite_difference_max_abs_error": jacobian_error,
            "eigenvalues": [[float(z.real), float(z.imag)] for z in eigenvalues3],
            "spectral_abscissa": float(max(z.real for z in eigenvalues3)),
        },
        "endogenous": {
            "threshold": threshold,
            "k1_5_branches": branch_at_15,
            "sample_trajectories": endogenous_samples,
            "finite_time_basin_ray_bracket": {"scale_low_extinction": section_lo,
                                               "scale_high_persistence": section_hi,
                                               "tested_ray": "s times the k=1.5 upper equilibrium",
                                               "horizon": 250.0, "dt": 0.05,
                                               "classification_cutoff_T": 0.1,
                                               "status": "EXPLORATORY; not the full basin boundary"},
            "equilibrium_branch_data": {"lower": low_branch, "upper": high_branch},
        },
        "artificial_world": {
            "state_count": WORLD_A.n_states, "action_count": 2,
            "query_counts": reconstruction_curve,
            "recursive_fidelity": recursive,
            "operational_metrics": {
                "R_w_after_31_queries": 1.0 - reconstruction_curve[-1]["rule_table_error"],
                "Gamma_w_after_31_queries": reconstruction_curve[-1]["gamma_w"],
                "Psi_w_policy_probe_example": self_model_accuracy((0, 1, 0, 1), (0, 1, 0, 1)),
                "Psi_w_shuffled_probe_control": self_model_accuracy((0, 1, 0, 1), (1, 1, 0, 0)),
                "interpretation": "Psi examples are detached scoring demonstrations; no self-model agent is implemented.",
            },
            "iteration_rule": "C_B(U) = lexicographically first 3-state Moore machine consistent with B reset experiments",
            "distance": "v2 rooted table distance: output/transition Hamming distance over reset-preserving state permutations",
        },
        "interpretation": [
            "The t=40 weak-coupling residual is a vector-field value, not an equilibrium error bound.",
            "Periodic forcing produces nonzero late-time variation in the simulated state; no equilibrium-convergence claim is made.",
            "The artificial-world results are software/identifiability diagnostics, not a confirmatory self-modeling study.",
            "Raw hexadecimal float values refer only to this Windows ARM64 Python run, not to the historical Windows or Ubuntu executables.",
        ],
    }
    # A compact CSV is used by the trajectory figure; the full integration trace is not retained.
    result_path = OUT / "results.json"
    result_path.write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({"results_path": str(result_path), "evidence_class": result["evidence_class"],
                      "historical": result["historical_euler_t40"], "weak_coupling": result["weak_coupling_a0_2_c0_2_t40"],
                      "plots": sorted(p.name for p in PLOTS.glob("*.svg"))}, indent=2))


if __name__ == "__main__":
    main()
