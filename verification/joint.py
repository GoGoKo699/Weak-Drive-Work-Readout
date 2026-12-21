#!/usr/bin/env python3
"""Build and test the four corrected joint effects in every spin sector.

Assemble high spins by compressing two half-sample measurements. Compare
the result with the independent tridiagonal collective angular momenta.
"""

from math import comb, sqrt


TOL = 1e-10


def zeros(size):
    return [[0.0] * size for _ in range(size)]


def symmetric_rotation(count, cosine, sine):
    """Real [[c,-s],[s,c]] tensor power, in the symmetric weight basis."""
    matrix = [[1.0]]
    # Split off one qubit from normalized weight states on both sides.
    for size in range(1, count + 1):
        new = zeros(size + 1)
        roots = [sqrt(r / size) for r in range(size + 1)]
        for r, row in enumerate(matrix):
            for t, value in enumerate(row):
                new[r][t] += value * roots[size-r] * roots[size-t] * cosine
                new[r+1][t] += value * roots[r+1] * roots[size-t] * sine
                new[r][t+1] -= value * roots[size-r] * roots[t+1] * sine
                new[r+1][t+1] += value * roots[r+1] * roots[t+1] * cosine
        matrix = new
    return matrix


def low_spin(n, q, j):
    """Diagonalize M by a tensor rotation, then take its spectral parts."""
    root = sqrt(q)
    rotation = symmetric_rotation(2*j, sqrt((1+root)/2), -sqrt((1-root)/2))
    eigenvalues = [2 * root * (j-r) / n for r in range(2*j+1)]
    effects = [zeros(2*j+1) for _ in range(4)]
    e00, plus, minus, e11 = effects
    for r, left in enumerate(rotation):
        for t, right in enumerate(rotation):
            for value, a, b in zip(eigenvalues, left, right):
                if value > 0:
                    plus[r][t] += value * a * b
                else:
                    minus[r][t] -= value * a * b
            initial = 0.5 - (j-r)/n
            e11[r][t] = (initial if r == t else 0) - minus[r][t]
            e00[r][t] = (1-initial if r == t else 0) - plus[r][t]
    return effects


def high_spin(n, q, j):
    """Compress the two count measurements and their common-threshold rule."""
    rotation = symmetric_rotation(j, sqrt(1-q), sqrt(q))
    h = range(j+1)
    # A Dicke state with a+r excitations splits into a on the first
    # half and r on the second with the indicated real amplitude.
    split = [[sqrt(comb(j, a)*comb(j, r)/comb(2*j, a+r)) for r in h] for a in h]
    effects = [zeros(2*j+1) for _ in range(4)]
    e00, plus, minus, e11 = effects
    for r in range(2*j+1):
        e00[r][r] = e11[r][r] = 0.5 - j/n
    for r in h:
        for t in h:
            # For first count a, the four weights multiplied by j are
            # j-max(a,b), (b-a)+, (a-b)+ and min(a,b). Sweep a,
            # updating the sum for (a-b)+ by the cumulative mass at b<=a.
            w = [rotation[r][b] * rotation[t][b] for b in h]
            total = sum(w)
            first = sum(b*w[b] for b in h)
            below = decrease = 0.0
            for a in h:
                i, k = a+r, a+t
                scale = (2/n) * split[a][r] * split[a][t]
                e00[i][k] += scale * (j*total - first - decrease)
                plus[i][k] += scale * (first - a*total + decrease)
                minus[i][k] += scale * decrease
                e11[i][k] += scale * (a*total - decrease)
                below += w[a]
                decrease += below
    return effects


def check_positive(effect):
    """Cholesky of effect + TOL*I. A finite numerical diagnostic only."""
    lower = zeros(len(effect))
    for i, row in enumerate(effect):
        for k in range(i+1):
            assert abs(row[k] - effect[k][i]) < TOL
            product = sum(x*y for x, y in zip(lower[i][:k], lower[k][:k]))
            if i == k:
                pivot = row[k] + TOL - product
                assert pivot > 0, (i, pivot)
                lower[i][i] = sqrt(pivot)
            else:
                lower[i][k] = (row[k] - product) / lower[k][k]


def check_pair(n, p):
    """Form the aligned POVM, restore label order, then test original p."""
    q = min(p, 1-p)
    assert 0 < q <= 0.5 and n*q >= 24 and n % 2 == 0
    sectors = []
    deficiency = [q*k/n for k in range(n+1)]
    reserve = [0.0] * (n+1)
    dimensions = [0] * (n+1)
    ladder = [0] * (n+1)
    for j in range(n//2+1):
        build = low_spin if 16*j < n else high_spin
        effects = build(n, q, j)
        start = n//2-j
        mult = comb(n, start) - (comb(n, start-1) if start else 0)
        sectors.append((j, start, mult, effects))
        for r in range(2*j+1):
            k = start + r
            weight = mult/comb(n, k)
            dimensions[k] += mult
            ladder[k] += mult * r * (2*j-r+1)
            reserve[k] += weight * start/n
            deficiency[k] -= weight * effects[2][r][r]

    if n == 96 and p == 0.25:
        # One-excitation layer of the worked example. The top spin has
        # 1/96 weight and gives the only provisional 10 contribution.
        assert abs(deficiency[1] - (1/384 - (3/4)**48 / 96**2)) < TOL
        assert abs(reserve[1] - 95/96**2) < TOL

    fill = []
    for k in range(n+1):
        assert dimensions[k] == comb(n, k)
        assert ladder[k] == k * dimensions[k]
        minor = min(k, n-k)
        assert reserve[k] >= 2*minor/(3*n) - TOL
        assert -TOL <= deficiency[k] <= q*minor/n + TOL
        ratio = deficiency[k]/reserve[k] if reserve[k] else 0
        assert -TOL <= ratio <= 1.5*q + TOL
        fill.append(ratio)

    averaged = [[0.0]*(n+1) for _ in range(4)]
    error = 0.0
    for j, start, mult, effects in sectors:
        for r in range(2*j+1):
            c = fill[start+r]*start/n
            for effect, sign in zip(effects, (-1, 1, 1, -1)):
                effect[r][r] += sign*c
        if p > 0.5:
            effects = [effects[i] for i in (1, 0, 3, 2)]
        for i, effect in enumerate(effects):
            check_positive(effect)
            for r, row in enumerate(effect):
                k = start + r
                averaged[i][k] += row[r] * mult/comb(n, k)
        # With a final bit swap, the off-diagonal changes sign.
        s = sqrt(p*(1-p)) * (1 if p <= 0.5 else -1)
        for r in range(2*j+1):
            for t in range(2*j+1):
                identity = int(r == t)
                initial = identity*(start+r)/n
                final = initial + identity*2*p*(j-r)/n
                if abs(t-r) == 1:
                    a = min(t, r)
                    final -= s*sqrt((a+1)*(2*j-a))/n
                aa, ab, ba, bb = (e[r][t] for e in effects)
                error = max(error, abs(aa+ab+ba+bb-identity),
                            abs(ba+bb-initial), abs(ab+bb-final))
    calibration = 0.0
    for k in range(n+1):
        x = k/n
        target = ((1-p)*(1-x), p*(1-x), p*x, (1-p)*x)
        for table, value in zip(averaged, target):
            calibration = max(calibration, abs(table[k]-value))
    assert max(error, calibration) < TOL, (n, p, error, calibration)
    print(f"Joint receiver: p={p:g}, n={n}, {len(sectors)} spins, "
          f"operator residual {error:.3g}, TPM residual {calibration:.3g}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    for count, flip in [(48, 0.5), (64, 0.375), (96, 0.25), (96, 0.75)]:
        check_pair(count, flip)
