"""Exact polynomial and numerical branch analysis for endogenous feedback."""

from __future__ import annotations

import json
import os
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from experiments.exact_interval import Interval, Jet2  # noqa: E402
from src.endogenous import EndogenousParameters, jacobian as jac4
from src.model import Parameters, equilibrium


def build_exact_objects():
    T, R, K = sp.symbols("T R K")
    a, b, c, d, e, f, g = map(sp.Rational, ("1.2", "0.35", "1.0", "0.30", "0.55", "0.25", "0.45"))
    A = c * (g * b + a * T * (e + f * T))
    B = g * b * d - a * T * (c * (e + f * T) - d * f * T)
    C = -a * f * T**2 * d
    P = sp.factor(A * R**2 + B * R + C)
    rprime = -sp.diff(P, T) / sp.diff(P, R)
    log_derivative_num = sp.factor(sp.together(
        1 / T + c * rprime / (c * R + d) - 2 * rprime / R + 1 / (1 - T)
    ).as_numer_denom()[0])
    stationary = sp.factor(sp.resultant(P, log_derivative_num, R) / T**3)
    stationary_poly = sp.Poly(sp.together(stationary).as_numer_denom()[0], T)
    # Store the primitive integer polynomial in both code and certificate so
    # human-readable and machine-readable enclosures use the same eliminant.
    stationary_poly = stationary_poly.primitive()[1]
    equilibrium_constraint = sp.factor(sp.resultant(
        P, K * c * R**2 * (1 - T) - T * (c * R + d), R
    ))
    threshold_resultant = sp.factor(sp.resultant(stationary, equilibrium_constraint, T))
    threshold_factors = [sp.Poly(poly, K) for poly, multiplicity in sp.factor_list(threshold_resultant)[1]]
    return (T, R, K, a, b, c, d, e, f, g, P, stationary_poly,
            equilibrium_constraint, threshold_factors)


def fold_non_degeneracy_interval(tlo: sp.Rational, thi: sp.Rational) -> dict[str, object]:
    """Enclose k'' and the reduced saddle-node coefficients by rational intervals."""
    Tlo = Fraction(int(tlo.p), int(tlo.q))
    Thi = Fraction(int(thi.p), int(thi.q))
    t_interval = Interval(Tlo, Thi)
    a, b, c, d, e, f, g = map(Fraction, ("6/5", "7/20", "1", "3/10", "11/20", "1/4", "9/20"))

    def coefficients(t):
        return (
            c * (g * b + a * t * (e + f * t)),
            g * b * d - a * t * (c * (e + f * t) - d * f * t),
            -a * f * t**2 * d,
        )

    A, B, C = coefficients(t_interval)
    discriminant = B**2 - 4 * A * C
    if discriminant.lo <= 0 or A.lo <= 0:
        raise RuntimeError("the positive quadratic-root interval is not separated")
    R_interval = (-B + discriminant.sqrt()) / (2 * A)
    if R_interval.lo <= 0:
        raise RuntimeError("the physical root interval is not strictly positive")

    T = Jet2.variable(t_interval, 0)
    R = Jet2.variable(R_interval, 1)
    AJ, BJ, CJ = coefficients(T)
    P = AJ * R**2 + BJ * R + CJ
    if P.grad[1].lo <= 0:
        raise RuntimeError("P_R is not separated from zero on the critical rectangle")
    Rprime = -P.grad[0] / P.grad[1]
    Rsecond = -(
        P.hess[0][0]
        + 2 * P.hess[0][1] * Rprime
        + P.hess[1][1] * Rprime**2
    ) / P.grad[1]

    K = T * (c * R + d) / (c * R**2 * (1 - T))
    Ksecond = (
        K.hess[0][0]
        + 2 * K.hess[0][1] * Rprime
        + K.hess[1][1] * Rprime**2
        + K.grad[1] * Rsecond
    )
    psi = c * R / (c * R + d)
    q = R * psi * (1 - T)
    beta = Fraction(7, 20)
    parameter_coefficient = beta * q.value
    quadratic_coefficient = -beta * q.value * Ksecond

    # Coarse, human-readable rational brackets are accepted only when the
    # independently propagated exact intervals fit strictly inside them.
    brackets = {
        "R": Interval(Fraction(39153703905, 10**11), Fraction(39153703906, 10**11)),
        "k_second_derivative": Interval(Fraction(432843, 10**4), Fraction(432844, 10**4)),
        "parameter_coefficient": Interval(Fraction(59, 1000), Fraction(64, 1000)),
        "quadratic_coefficient": Interval(Fraction(-14, 5), Fraction(-5, 2)),
    }
    calculated = {
        "R": R_interval,
        "k_second_derivative": Ksecond,
        "parameter_coefficient": parameter_coefficient,
        "quadratic_coefficient": quadratic_coefficient,
    }
    for name, enclosure in brackets.items():
        actual = calculated[name]
        if not (enclosure.lo < actual.lo <= actual.hi < enclosure.hi):
            raise RuntimeError(f"exact interval does not fit the claimed {name} bracket: {actual}")
    if Ksecond.lo <= 0 or parameter_coefficient.lo <= 0 or quadratic_coefficient.hi >= 0:
        raise RuntimeError("fold transversality or quadratic nondegeneracy sign failed")
    return {
        "method": "Exact rational interval arithmetic with square-root bounds at scale 10^24 and second-order automatic differentiation.",
        "T_interval": [str(Tlo), str(Thi)],
        "R_interval": brackets["R"].as_pair(),
        "k_second_derivative_interval": brackets["k_second_derivative"].as_pair(),
        "reduced_parameter_derivative_beta_q_interval": brackets["parameter_coefficient"].as_pair(),
        "reduced_quadratic_coefficient_minus_beta_q_kpp_interval": brackets["quadratic_coefficient"].as_pair(),
        "k_second_derivative_positive": True,
        "parameter_transversality_positive": True,
        "reduced_quadratic_coefficient_nonzero": True,
    }


def exact_threshold_certificate():
    (T, R, K, a, b, c, d, e, f, g, P, stationary_poly,
     constraint, threshold_factors) = build_exact_objects()
    tlo, thi = sp.Rational(2290853819477, 10**13), sp.Rational(2290853819478, 10**13)
    klo, khi = sp.Rational(134048154236, 10**11), sp.Rational(134048154237, 10**11)
    if stationary_poly.count_roots(0, 1) != 1 or stationary_poly.count_roots(tlo, thi) != 1:
        raise RuntimeError("stationary point is not uniquely isolated in (0,1)")
    t_signs = (sp.sign(stationary_poly.eval(tlo)), sp.sign(stationary_poly.eval(thi)))
    if t_signs != (-1, 1):
        raise RuntimeError(f"stationary polynomial endpoint signs unexpected: {t_signs}")
    if sp.gcd(stationary_poly, stationary_poly.diff()).degree() != 0:
        raise RuntimeError("stationary polynomial is not square-free")
    if stationary_poly.diff().count_roots(tlo, thi) != 0:
        raise RuntimeError("stationary root derivative is not separated from zero")

    # Associate the isolated stationary T root with the physical positive root
    # of P and enclose k(T) using exact algebraic endpoint evaluations.
    A = sp.Poly(P, R).coeff_monomial(R**2)
    B = sp.Poly(P, R).coeff_monomial(R)
    C = sp.Poly(P, R).coeff_monomial(1)

    def physical_r_at(tv):
        av, bv, cv = (sp.simplify(value.subs(T, tv)) for value in (A, B, C))
        return sp.simplify((-bv + sp.sqrt(bv**2 - 4 * av * cv)) / (2 * av))

    rlo, rhi = physical_r_at(tlo), physical_r_at(thi)
    rprime = -sp.diff(P, T) / sp.diff(P, R)
    dlogk = sp.factor(1 / T + c * rprime / (c * R + d)
                      - 2 * rprime / R + 1 / (1 - T))
    endpoint_derivative_signs = [
        int(sp.sign(sp.simplify(dlogk.subs({T: tv, R: physical_r_at(tv)}))))
        for tv in (tlo, thi)
    ]
    if endpoint_derivative_signs != [-1, 1]:
        raise RuntimeError(f"physical-branch derivative signs unexpected: {endpoint_derivative_signs}")
    kval = lambda tv, rv: sp.simplify(tv * (c * rv + d) / (c * rv**2 * (1 - tv)))
    k_rect_lower, k_rect_upper = kval(tlo, rhi), kval(thi, rlo)
    if sp.sign(k_rect_lower - klo) != 1 or sp.sign(khi - k_rect_upper) != 1:
        raise RuntimeError("exact physical-branch enclosure does not fit inside the isolated k interval")

    candidates = [poly for poly in threshold_factors if poly.count_roots(klo, khi) == 1]
    if len(candidates) != 1:
        raise RuntimeError("threshold polynomial factor is not uniquely isolated")
    kpoly = candidates[0]
    if kpoly.degree() != 7 or kpoly.count_roots(klo, khi) != 1:
        raise RuntimeError("threshold factor degree or root count mismatch")
    k_signs = (sp.sign(kpoly.eval(klo)), sp.sign(kpoly.eval(khi)))
    if k_signs != (-1, 1):
        raise RuntimeError(f"threshold polynomial endpoint signs unexpected: {k_signs}")
    if sp.gcd(kpoly, kpoly.diff()).degree() != 0:
        raise RuntimeError("threshold polynomial factor is not square-free")
    beta = sp.Rational(7, 20)
    return {
        "stationary_polynomial": [str(v) for v in stationary_poly.all_coeffs()],
        "stationary_root_interval": [str(tlo), str(thi)],
        "stationary_root_interval_decimal": [str(sp.N(tlo, 15)), str(sp.N(thi, 15))],
        "stationary_root_count_open_0_1": int(stationary_poly.count_roots(0, 1)),
        "stationary_polynomial_square_free": True,
        "stationary_derivative_root_count_in_interval": int(stationary_poly.diff().count_roots(tlo, thi)),
        "physical_branch_log_derivative_endpoint_signs": endpoint_derivative_signs,
        "physical_r_endpoint_decimal": [str(sp.N(rlo, 18)), str(sp.N(rhi, 18))],
        "exact_rectangle_k_enclosure_inside_isolated_interval": True,
        "threshold_polynomial": [str(v) for v in kpoly.all_coeffs()],
        "kcrit_interval": [str(klo), str(khi)],
        "kcrit_interval_decimal": [str(sp.N(klo, 15)), str(sp.N(khi, 15))],
        "kcrit_root_count_in_interval": int(kpoly.count_roots(klo, khi)),
        "threshold_polynomial_square_free": True,
        "kcrit_endpoint_signs": list(map(int, k_signs)),
        "alpha_crit_interval_beta_0_35": [str(klo * beta), str(khi * beta)],
        "alpha_crit_interval_decimal": [str(sp.N(klo * beta, 15)), str(sp.N(khi * beta, 15))],
        "fold_non_degeneracy": fold_non_degeneracy_interval(tlo, thi),
        "P_R_T": str(P),
    }


def positive_root_r(Tvalue: float, p: Parameters) -> float:
    return equilibrium(p, Tvalue)[0]


def k_of_T(Tvalue: float, p: Parameters, T_max: float = 1.0) -> float:
    r, psi, _gamma = equilibrium(p, Tvalue)
    return Tvalue / (r * psi * (1.0 - Tvalue / T_max))


def bisect_monotone(function, target: float, lo: float, hi: float, increasing: bool, iterations: int = 100) -> float:
    flo, fhi = function(lo) - target, function(hi) - target
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        raise ValueError("target is not bracketed")
    for _ in range(iterations):
        mid = (lo + hi) / 2.0
        fm = function(mid) - target
        if (increasing and fm < 0) or (not increasing and fm > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def branch_record(Tvalue: float, k: float, base: Parameters, beta: float = 0.35, T_max: float = 1.0):
    r, psi, gamma = equilibrium(base, Tvalue)
    p4 = EndogenousParameters(a=base.a, b=base.b, c=base.c, d=base.d, e=base.e,
                              f=base.f, g=base.g, alpha=beta * k, beta=beta, T_max=T_max)
    matrix = np.array(jac4((r, psi, gamma, Tvalue), p4), dtype=float)
    eigenvalues = np.linalg.eigvals(matrix)
    spectral_abscissa = float(max(z.real for z in eigenvalues))
    if abs(spectral_abscissa) < 1e-8:
        classification = "nonhyperbolic fold candidate"
    else:
        classification = "stable" if spectral_abscissa < 0 else "saddle/unstable"
    return {
        "T": Tvalue, "R": r, "Psi": psi, "Gamma": gamma, "k": k,
        "alpha": beta * k, "eigenvalues": [[float(z.real), float(z.imag)] for z in eigenvalues],
        "spectral_abscissa": spectral_abscissa,
        "classification_at_sample": classification,
    }


def main():
    certificate = exact_threshold_certificate()
    p = Parameters()
    kcrit = 1.3404815423632166
    tcrit = 0.2290853819477238
    critical_state = equilibrium(p, tcrit)
    fold_record = branch_record(tcrit, kcrit, p)
    k_sample = 1.5
    lo_t = bisect_monotone(lambda t: k_of_T(t, p), k_sample, 1e-8, tcrit, increasing=False)
    hi_t = bisect_monotone(lambda t: k_of_T(t, p), k_sample, tcrit, 1.0 - 1e-8, increasing=True)
    branch_records = [branch_record(t, k_sample, p) for t in (lo_t, hi_t)]
    result = {
        "classification": "EXACT_ARITHMETIC_VERIFIED",
        "parameters": {"a": 1.2, "b": 0.35, "c": 1.0, "d": 0.30, "e": 0.55, "f": 0.25, "g": 0.45, "T_max": 1.0},
        "threshold_certificate": certificate,
        "critical_point_numeric": {"T": tcrit, "R": critical_state[0], "Psi": critical_state[1], "Gamma": critical_state[2], "k": kcrit, "alpha_at_beta_0_35": 0.35 * kcrit},
        "fold_jacobian_numeric": fold_record,
        "k_1_5_positive_branches": branch_records,
        "notes": [
            "The threshold polynomial interval is exact-rational/Sturm isolated; branch eigenvalues are floating-point diagnostics.",
            "The extinction equilibrium exists and is locally stable for every positive alpha and beta.",
            "At k=1.5 the lower branch has a positive dominant eigenvalue and the upper branch is Hurwitz by the analytic Schur criterion; sampled eigenvalues remain diagnostics.",
        ],
    }
    output_dir = Path(os.environ.get(
        "THEORY_OF_ME_PHASE2B_OUTPUT_DIR",
        Path(__file__).resolve().parents[1] / "evidence" / "phase2b",
    ))
    output = output_dir / "threshold_analysis.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
