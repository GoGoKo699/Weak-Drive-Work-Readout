#!/usr/bin/env python3
"""Check finite-copy work POVM identities with standard-library arithmetic."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path
from math import comb, isqrt, sqrt


PRECISION = 10**24


def sqrt_interval(value):
    """Enclose a nonnegative rational square root by rational endpoints."""
    scaled_square = Fraction(value) * PRECISION**2
    lower = isqrt(scaled_square.numerator // scaled_square.denominator)
    exact = lower**2 == scaled_square
    return Fraction(lower, PRECISION), Fraction(lower + (not exact), PRECISION)


def check_trace_norm():
    for n in range(1, 65):
        expectation = Fraction(
            sum(comb(n, k) * abs(n - 2 * k) for k in range(n + 1)), 2**n
        )
        h = n // 2
        normalized = Fraction(comb(2 * h, h), 4**h)
        assert expectation / n == normalized, n
    print("Trace norm: exact fair-sign sum for n = 1 through 64.")


def check_two_copy():
    # For 0 < p < 1, positivity of a signed effect requires
    # p*x >= t^2. Positivity of the zero effect requires
    # (1-p)*(1-2*x) >= 2*t^2. Here t = sqrt(p*(1-p)/2).
    # These bounds meet at x = (1-p)/2 in the triplet middle state.
    # The singlet then has the same weight y in both signed effects.
    for denominator in range(2, 61):
        for numerator in range(1, denominator):
            p = Fraction(numerator, denominator)
            bond_squared = p * (1 - p) / 2
            x_lower = bond_squared / p
            x_upper = (1 - 2 * bond_squared / (1 - p)) / 2
            assert x_lower == x_upper == (1 - p) / 2

            x = x_lower
            y = p - x
            assert (x + y) / 2 == p / 2
            assert p * x == bond_squared
            assert (1 - p) * (1 - 2 * x) == 2 * bond_squared
            assert (0 <= y and 1 - 2 * y >= 0) == (
                Fraction(1, 3) <= p <= Fraction(2, 3)
            )
    print("Two copies: exact matched triplet bounds and singlet window [1/3, 2/3].")


def gram_entry(left, right):
    return sum(value * right.get(index, 0) for index, value in left.items())


def check_simple_receiver():
    # The matrix identities are polynomial in a and b. Rational values
    # exercise them directly without rounding the computational-basis entries.
    a, b = Fraction(1, 7), Fraction(1, 11)
    for n in (2, 3, 4):
        words = range(2**n)
        masks = [1 << bit for bit in range(n)]
        p = n * (a**2 + n * b**2)
        s = n * a * b * (n - 1)
        plus_columns = []
        minus_columns = []
        for word in words:
            ones = word.bit_count()
            plus = {word: -b * (n - ones)}
            minus = {word: b * ones}
            plus.update({word | mask: a for mask in masks if not word & mask})
            minus.update({word ^ mask: a for mask in masks if word & mask})
            plus_columns.append(plus)
            minus_columns.append(minus)

        for word in words:
            ones = word.bit_count()
            for other in words:
                plus = gram_entry(plus_columns[word], plus_columns[other])
                minus = gram_entry(minus_columns[word], minus_columns[other])
                if word == other:
                    filler = b**2 * ones * (n - ones)
                    assert plus + filler == p * (n - ones) / n
                    assert minus + filler == p * ones / n
                    expected = p * (n - 2 * ones) / n
                else:
                    expected = -s / n if (word ^ other).bit_count() == 1 else 0
                assert plus - minus == expected, (n, word, other)

    for p in (Fraction(1, 64), Fraction(1, 100), Fraction(1, 256)):
        n = (6 * p.denominator + p.numerator - 1) // p.numerator
        rhs = Fraction(n, (n - 1)**2) * (1 - p) / p
        root_lower, root_upper = sqrt_interval(1 - 4 * rhs)
        alpha_lower = (1 - root_upper) / 2
        alpha_upper = (1 - root_lower) / 2
        assert 0 < alpha_lower <= alpha_upper < Fraction(1, 2)
        _, a_upper = sqrt_interval(alpha_upper * p / n)
        _, b_upper = sqrt_interval((1 - alpha_lower) * p / n**2)
        norm_upper = 2 * (a_upper * (n + 1) / 2 + b_upper * n)**2
        norm_upper += b_upper**2 * n**2 / 2
        assert norm_upper < 1
    print("Simple receiver: rational matrix identities and certified norm bounds.")


def integer_sqrt_interval(square):
    lower = isqrt(square)
    return lower, lower + (lower**2 != square)


def check_energy_layer(p, n, k):
    # Each integer endpoint represents a value divided by scale. This
    # choice represents the TPM budgets exactly and encloses the bond
    # radicals using only integer square roots.
    scale = PRECISION * n * p.denominator
    budget_plus = PRECISION * p.numerator * (n - k)
    budget_minus = PRECISION * p.numerator * k
    square_scale = PRECISION**2 * p.numerator * (p.denominator - p.numerator)
    twice_m = n - 2 * k
    smaller = min(k, n - k)
    layer_size = comb(n, smaller)
    spin_tail_count = layer_size
    mean_lower_numerator = 0
    mean_upper_numerator = 0
    row_bounds = []
    total_multiplicity = 0

    for excess in range(smaller + 1):
        twice_j = abs(twice_m) + 2 * excess
        raised = (twice_j - twice_m) // 2
        lowered = (twice_j + twice_m) // 2
        upper_bond = integer_sqrt_interval(square_scale * raised * (lowered + 1))
        lower_bond = integer_sqrt_interval(square_scale * lowered * (raised + 1))

        raw_plus = [0, 0]
        raw_minus = [0, 0]
        for bond, twice_midpoint in ((upper_bond, twice_m + 1), (lower_bond, twice_m - 1)):
            # + uses a negative off-diagonal, - a positive one. Their
            # difference on either side of the selected midpoint is -u.
            target = raw_plus if twice_midpoint >= 0 else raw_minus
            target[0] += bond[0]
            target[1] += bond[1]
        h_lower = max(raw_plus[0] - budget_plus, raw_minus[0] - budget_minus)
        h_upper = max(raw_plus[1] - budget_plus, raw_minus[1] - budget_minus)

        next_count = spin_tail_count * (smaller - excess) // (n - smaller + excess + 1)
        multiplicity = spin_tail_count - next_count
        assert multiplicity > 0
        spin_tail_count = next_count
        total_multiplicity += multiplicity
        mean_lower_numerator += multiplicity * h_lower
        mean_upper_numerator += multiplicity * h_upper
        row_bounds.append(
            budget_plus + budget_minus + 2 * h_upper + upper_bond[1] + lower_bond[1]
        )

    assert total_multiplicity == layer_size and spin_tail_count == 0
    # h >= raw_± - budget_± by its definition. The certified sign of
    # its layer average therefore makes both diagonal fillers positive.
    assert mean_upper_numerator <= 0, (p, n, k)
    # The correction h - E[h] has exactly zero layer average and is
    # common to both signs. Only its norm bound requires root enclosures.
    assert Fraction(budget_plus - budget_minus, scale) == p * twice_m / n
    row_upper = Fraction(
        max(row_bounds) * layer_size - 2 * mean_lower_numerator, scale * layer_size
    )
    assert row_upper < 1, (p, n, k)
    return row_upper


def check_bond_receiver():
    probabilities = (Fraction(1, 64), Fraction(64, 4097), Fraction(1, 100), Fraction(1, 256))
    for p in probabilities:
        n = (64 * p.denominator + p.numerator - 1) // p.numerator
        anchors = {0, 1, 2, n // 8, n // 4 - 1, n // 4, n // 4 + 1, n // 2 - 1, n // 2}
        layers = sorted(anchors | {n - k for k in anchors})
        measured_upper = max(check_energy_layer(p, n, k) for k in layers)
        _, s_upper = sqrt_interval(p * (1 - p))
        universal_upper = 2 * p + 3 * s_upper * Fraction(n + 1, n)
        assert measured_upper <= universal_upper < 1
        print(
            f"Bond receiver: p = {p}, n = {n}, {len(layers)} layers, "
            f"largest enclosed row sum = {float(measured_upper):.8f}."
        )


def check_alternating_receiver():
    """Numerically test the alternating split and selected layer budgets."""
    for p in (Fraction(1, 128), Fraction(3, 401), Fraction(1, 256)):
        n = 2 * ((p.denominator + p.numerator - 1) // p.numerator)
        bond_scale = sqrt(p * (1 - p)) / n
        p = float(p)
        tolerance = 1e-12
        for j in (0, 1, 2, n // 8, n // 4, n // 2 - 1, n // 2):
            previous_bond = previous_split = 0.0
            for r in range(2 * j + 1):
                bond = bond_scale * sqrt((r + 1) * (2 * j - r))
                raw_diagonal = previous_bond + bond
                target_mean = 2 * p * (j - r) / n
                clipped_mean = min(raw_diagonal, max(-raw_diagonal, target_mean))
                split = clipped_mean - previous_split
                assert abs(split) <= bond + tolerance, (p, n, j, r)
                previous_bond, previous_split = bond, split
            assert abs(previous_split) <= tolerance, (p, n, j)

        largest_correction = -p
        for k in (0, 1, 2, n // 8, n // 4 - 1, n // 4, n // 2 - 1, n // 2):
            m = n // 2 - k
            layer_size = comb(n, k)
            spin_tail_count = layer_size
            mean_correction = 0.0
            for j in range(m, n // 2 + 1):
                r = j - m
                upper_bond = bond_scale * sqrt((r + 1) * (2 * j - r))
                lower_bond = bond_scale * sqrt(r * (2 * j - r + 1))
                diagonal = upper_bond + lower_bond
                correction = (max(diagonal, abs(2 * p * m / n)) - p) / 2
                next_count = spin_tail_count * (k - r) // (n - k + r + 1)
                weight = (spin_tail_count - next_count) / layer_size
                mean_correction += weight * correction
                spin_tail_count = next_count
            assert mean_correction <= tolerance, (p, n, k)
            largest_correction = max(largest_correction, mean_correction)
        print(
            f"Alternating receiver: p = {p:.8g}, n = {n}, selected spins and layers, "
            f"largest mean correction = {largest_correction:.3g} (floating point)."
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    check_trace_norm()
    check_two_copy()
    check_simple_receiver()
    check_bond_receiver()
    check_alternating_receiver()
    run_path(str(Path(__file__).with_name("joint.py")), run_name="__main__")
    run_path(str(Path(__file__).with_name("common.py")), run_name="__main__")
