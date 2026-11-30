"""Small exact-rational interval and second-order automatic-differentiation tools."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("interval lower bound exceeds upper bound")

    @classmethod
    def point(cls, value: int | Fraction) -> "Interval":
        value = Fraction(value)
        return cls(value, value)

    def __add__(self, other: int | Fraction | "Interval") -> "Interval":
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other: int | Fraction | "Interval") -> "Interval":
        return self + -as_interval(other)

    def __rsub__(self, other: int | Fraction | "Interval") -> "Interval":
        return as_interval(other) - self

    def __mul__(self, other: int | Fraction | "Interval") -> "Interval":
        other = as_interval(other)
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def reciprocal(self) -> "Interval":
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval denominator contains zero")
        return Interval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other: int | Fraction | "Interval") -> "Interval":
        return self * as_interval(other).reciprocal()

    def __rtruediv__(self, other: int | Fraction | "Interval") -> "Interval":
        return as_interval(other) / self

    def __pow__(self, exponent: int) -> "Interval":
        if exponent < 0:
            return (self ** (-exponent)).reciprocal()
        result = Interval.point(1)
        base = self
        power = exponent
        while power:
            if power & 1:
                result = result * base
            base = base * base
            power //= 2
        return result

    def sqrt(self, scale: int = 10**24) -> "Interval":
        if self.lo < 0:
            raise ValueError("square-root interval starts below zero")
        lo = sqrt_rational_bounds(self.lo, scale)[0]
        hi = sqrt_rational_bounds(self.hi, scale)[1]
        return Interval(lo, hi)

    def as_pair(self) -> list[str]:
        return [str(self.lo), str(self.hi)]


def as_interval(value: int | Fraction | Interval) -> Interval:
    return value if isinstance(value, Interval) else Interval.point(Fraction(value))


def sqrt_rational_bounds(value: Fraction, scale: int = 10**24) -> tuple[Fraction, Fraction]:
    """Return exact rational lower/upper bounds enclosing sqrt(value)."""
    value = Fraction(value)
    if value < 0 or scale <= 0:
        raise ValueError("square root needs a nonnegative rational and positive scale")
    scaled_square = (value.numerator * scale * scale) // value.denominator
    lower_numerator = isqrt(scaled_square)
    lower = Fraction(lower_numerator, scale)
    if lower * lower == value:
        return lower, lower
    return lower, Fraction(lower_numerator + 1, scale)


@dataclass(frozen=True)
class Jet2:
    """An interval value with first and second partial derivatives in two variables."""

    value: Interval
    grad: tuple[Interval, Interval] = (Interval.point(0), Interval.point(0))
    hess: tuple[tuple[Interval, Interval], tuple[Interval, Interval]] = (
        (Interval.point(0), Interval.point(0)),
        (Interval.point(0), Interval.point(0)),
    )

    @classmethod
    def constant(cls, value: int | Fraction | Interval) -> "Jet2":
        return cls(as_interval(value))

    @classmethod
    def variable(cls, value: Interval, index: int) -> "Jet2":
        if index not in (0, 1):
            raise ValueError("Jet2 has exactly two variables")
        unit = Interval.point(1)
        zero = Interval.point(0)
        return cls(value, (unit, zero) if index == 0 else (zero, unit))

    def __add__(self, other: int | Fraction | Interval | "Jet2") -> "Jet2":
        other = as_jet(other)
        return Jet2(
            self.value + other.value,
            tuple(self.grad[i] + other.grad[i] for i in range(2)),
            tuple(tuple(self.hess[i][j] + other.hess[i][j] for j in range(2)) for i in range(2)),
        )

    __radd__ = __add__

    def __neg__(self) -> "Jet2":
        return Jet2(
            -self.value,
            tuple(-x for x in self.grad),
            tuple(tuple(-x for x in row) for row in self.hess),
        )

    def __sub__(self, other: int | Fraction | Interval | "Jet2") -> "Jet2":
        return self + -as_jet(other)

    def __rsub__(self, other: int | Fraction | Interval | "Jet2") -> "Jet2":
        return as_jet(other) - self

    def __mul__(self, other: int | Fraction | Interval | "Jet2") -> "Jet2":
        other = as_jet(other)
        grad = tuple(self.grad[i] * other.value + self.value * other.grad[i] for i in range(2))
        hess = tuple(
            tuple(
                self.hess[i][j] * other.value
                + self.grad[i] * other.grad[j]
                + self.grad[j] * other.grad[i]
                + self.value * other.hess[i][j]
                for j in range(2)
            )
            for i in range(2)
        )
        return Jet2(self.value * other.value, grad, hess)

    __rmul__ = __mul__

    def reciprocal(self) -> "Jet2":
        value_inverse = self.value.reciprocal()
        grad = tuple(-self.grad[i] / (self.value**2) for i in range(2))
        hess = tuple(
            tuple(
                2 * self.grad[i] * self.grad[j] / (self.value**3)
                - self.hess[i][j] / (self.value**2)
                for j in range(2)
            )
            for i in range(2)
        )
        return Jet2(value_inverse, grad, hess)

    def __truediv__(self, other: int | Fraction | Interval | "Jet2") -> "Jet2":
        return self * as_jet(other).reciprocal()

    def __rtruediv__(self, other: int | Fraction | Interval | "Jet2") -> "Jet2":
        return as_jet(other) * self.reciprocal()

    def __pow__(self, exponent: int) -> "Jet2":
        if exponent < 0:
            return (self ** (-exponent)).reciprocal()
        result = Jet2.constant(1)
        base = self
        power = exponent
        while power:
            if power & 1:
                result = result * base
            base = base * base
            power //= 2
        return result


def as_jet(value: int | Fraction | Interval | Jet2) -> Jet2:
    return value if isinstance(value, Jet2) else Jet2.constant(value)
