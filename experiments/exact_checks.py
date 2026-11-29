"""Exact rational elimination checks for the constant-input equilibrium."""

from fractions import Fraction as Q
from sympy import Symbol, expand, factor, Rational, simplify


def exact_coefficients(a, b, c, d, e, f, g, tech):
    A = c * (g * b + a * tech * (e + f * tech))
    B = g * b * d - a * tech * (c * (e + f * tech) - d * f * tech)
    C = -a * f * tech**2 * d
    return A, B, C


def verify_identity(parameters):
    a, b, c, d, e, f, g, tech = parameters
    x = Symbol("R")
    psi = c * x / (c * x + d)
    gamma = (e * psi + f * tech) / g
    A, B, C = exact_coefficients(a, b, c, d, e, f, g, tech)
    cleared_residual = simplify(
        g * (c * x + d) * (a * tech * gamma * (1 - x) - b * x)
        + (A * x**2 + B * x + C)
    )
    return expand(cleared_residual)


def main():
    values = tuple(map(Q, ("1.2", "0.35", "1.0", "0.30", "0.55", "0.25", "0.45", "1.0")))
    if verify_identity(values) != 0:
        raise RuntimeError("exact equilibrium-elimination identity failed")
    A, B, C = exact_coefficients(*values)
    p_at_zero = C
    p_at_one = A + B + C
    if not (A > 0 and C < 0 and p_at_one > 0):
        raise RuntimeError("exact physical-root sign conditions failed")

    # Adversarial exact-rational parameter grid; decimals are parsed as base-10 rationals.
    cases = 0
    for aa in (Q("0.2"), Q("1.2"), Q("2.5")):
        for cc in (Q("0.2"), Q("1.0"), Q("2.5")):
            p = (aa, Q("0.35"), cc, Q("0.30"), Q("0.55"), Q("0.25"), Q("0.45"), Q("1.0"))
            if verify_identity(p) != 0:
                raise RuntimeError(f"exact identity failed for a={aa}, c={cc}")
            a0, b0, c0, d0, e0, f0, g0, t0 = p
            aa0, bb0, cc0 = exact_coefficients(*p)
            if aa0 <= 0 or cc0 >= 0 or aa0 + bb0 + cc0 != g0 * b0 * (c0 + d0):
                raise RuntimeError("exact polynomial endpoint identity failed")
            cases += 1
    print({
        "status": "EXACT_ARITHMETIC_VERIFIED",
        "identity": "g(cR+d)(aT*Gamma*(1-R)-bR)=-(A R^2+B R+C)",
        "nominal_A": str(A),
        "nominal_B": str(B),
        "nominal_C": str(C),
        "P_0": str(p_at_zero),
        "P_1": str(p_at_one),
        "exact_grid_cases": cases,
    })


if __name__ == "__main__":
    main()
