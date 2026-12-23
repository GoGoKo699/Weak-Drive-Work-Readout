#!/usr/bin/env python3
"""Standard-library finite checks of the shared weak-drive copy law."""

from math import atan2, comb, cos, sin, sqrt
from pathlib import Path
from runpy import run_path

joint = run_path(str(Path(__file__).with_name("joint.py")))
zeros = joint["zeros"]
check_positive = joint["check_positive"]
TOL = joint["TOL"]


def spectral_parts(matrix):
    """Jacobi diagonalization for small real symmetric compressions."""
    a = [row[:] for row in matrix]
    size = len(a)
    v = zeros(size)
    for i in range(size):
        v[i][i] = 1.0
    for _ in range(100 * size**2):
        i, j = max(((i, j) for j in range(size) for i in range(j)),
                   key=lambda pair: abs(a[pair[0]][pair[1]]))
        if abs(a[i][j]) < 1e-19:
            break
        angle = atan2(2*a[i][j], a[i][i]-a[j][j])/2
        c, s = cos(angle), sin(angle)
        for row in a + v:
            row[i], row[j] = c*row[i]+s*row[j], -s*row[i]+c*row[j]
        for k in range(size):
            u, w = a[i][k], a[j][k]
            a[i][k], a[j][k] = c*u+s*w, -s*u+c*w
        a[i][j] = a[j][i] = 0.0
    else:
        raise AssertionError("Jacobi iteration did not converge")
    out = [zeros(size), zeros(size)]
    for k in range(size):
        part = out[int(a[k][k] < 0)]
        for i in range(size):
            for j in range(size):
                part[i][j] += abs(a[k][k])*v[i][k]*v[j][k]
    return out, sum(abs(a[k][k]) for k in range(size))


def weighted_end(x, c, levels, n=None):
    """Use p=c/n for the finite spin or the limiting weighted Jacobi matrix."""
    h = (1-x)/(1+x)
    w = [(1-h)*h**r for r in range(levels)]
    y = zeros(levels)
    inv = 1/n if n else 0.0
    for r in range(levels):
        y[r][r] = w[r]*(x-2*r*inv)
        if r+1 < levels:
            off = -sqrt((1-c*inv)*(x-r*inv)*(r+1)/c)
            y[r][r+1] = y[r+1][r] = off*sqrt(w[r]*w[r+1])
    parts, cost = spectral_parts(y)
    for a in parts:
        for i in range(levels):
            for j in range(levels):
                a[i][j] /= sqrt(w[i]*w[j])
        check_positive(a)
    assert abs(sum(w[r]*(parts[0][r][r]+parts[1][r][r])
                   for r in range(levels)) - cost) < TOL
    return parts, cost


def check_limit():
    for x in (0.25, 0.5, 0.75, 0.875):
        c = 1.0
        # On two levels the trace norm comes directly from the trace
        # and determinant. The negative determinant here matters.
        h = (1-x)/(1+x)
        trace = (1-h**2)*x
        determinant = (1-h)**2*h*(x*x-x/c)
        assert determinant < 0
        exact = sqrt(trace**2-4*determinant)
        _, two = weighted_end(x, c, 2)
        assert abs(exact-two) < TOL
        _, limit = weighted_end(x, c, 6)
        assert two <= limit+TOL and limit <= 1+TOL
        errors = []
        for n in (512, 4096, 32768):
            _, finite = weighted_end(x, c, 6, n)
            errors.append(abs(finite-limit))
        assert errors[0] > errors[1] > errors[2] and errors[2] < 0.001
    print("Geometric weights and compressed trace norms verified at four polarizations.")


def interior(n, p, N, levels):
    """Combine two finite ends with every remaining bond and diagonal."""
    assert 2*levels <= N+1
    parts, _ = weighted_end(N/n, n*p, levels, n)
    effects = [zeros(N+1) for _ in range(4)]
    same0, plus, minus, same1 = effects
    for i in range(levels):
        for j in range(levels):
            sign = (-1)**(i+j)
            for a, b, matrix in ((plus, minus, parts[0]), (minus, plus, parts[1])):
                a[i][j] += p*matrix[i][j]
                b[N-i][N-j] += sign*p*matrix[i][j]
    for i in range(levels, N-levels+1):
        diag = p*(N-2*i)/n
        (plus if diag >= 0 else minus)[i][i] += abs(diag)
    for i in range(levels-1, N-levels+1):
        bond = sqrt(p*(1-p)*(i+1)*(N-i))/n
        for a, sign in ((plus, -1), (minus, 1)):
            a[i][i] += bond/2
            a[i+1][i+1] += bond/2
            a[i+1][i] += sign*bond/2
            a[i][i+1] += sign*bond/2
    for i in range(N+1):
        initial = (n-N+2*i)/(2*n)
        for j in range(N+1):
            same0[i][j] = (1-initial)*(i == j)-plus[i][j]
            same1[i][j] = initial*(i == j)-minus[i][j]
    return effects


def polar(n, p, N):
    """Compress the two-site projectors directly using the other N-2 sites."""
    eta = 3/8
    effects = [zeros(N+1) for _ in range(4)]
    final_kets = ((sqrt(1-p), sqrt(p)), (-sqrt(p), sqrt(1-p)))
    for initial in (0, 1):
        for b, ket in enumerate(final_kets):
            a = effects[2*initial+b]
            for rest in range(N-1):
                left = rest+initial
                v = [ket[r]*sqrt(comb(N-2, rest)/comb(N, left+r))
                     for r in (0, 1)]
                for r in (0, 1):
                    for s in (0, 1):
                        a[left+r][left+s] += (N/n)*v[r]*v[s]
    v = [1, -(1-2*p)*sqrt(2/(p*(1-p)*(N-1))), -sqrt(6/((N-1)*(N-2)))]
    # Check the independent component formula against both weighted spans.
    a1 = sqrt(N/((1-p)*(N-1)))
    a2 = -sqrt(2*N/(p*(N-1)*(N-2)))
    t1 = -sqrt(N/(p*(N-1)))
    t2 = sqrt(p/(1-p))*a2
    for coeff, ket, weights in (((a1, a2), final_kets[0], (1, 2)),
                                ((t1, t2), final_kets[1], (N-2, N-3))):
        cost = sum(a*a/b for a, b in zip(coeff, weights))
        assert eta*(N-1)*cost/N <= 1
        vector = [0.0]*3
        for i, entry in enumerate(coeff):
            vector[i] += entry*ket[0]*sqrt((N-1-i)/N)
            vector[i+1] += entry*ket[1]*sqrt((i+2)/N)
        assert max(abs(x-y) for x, y in zip(vector, v)) < TOL
    for a, sign in zip(effects, (1, -1, -1, 1)):
        for i, u in enumerate(v, 1):
            for j, w in enumerate(v, 1):
                amount = sign*eta*u*w/n
                a[i][j] += amount
                a[N-i][N-j] += (-1)**(i+j)*amount
        if sign == 1:
            for i in range(N+1):
                a[i][i] += (1-N/n)/2
    assert abs(effects[2][1][1]-(1-p-eta)/n) < TOL
    return effects


def check_block(n, p, N, effects):
    for a in effects:
        check_positive(a)
    for i in range(N+1):
        for j in range(N+1):
            d = int(i == j)
            initial = d*(n-N+2*i)/(2*n)
            final = initial+d*p*(N-2*i)/n
            if abs(i-j) == 1:
                r = min(i, j)
                final -= sqrt(p*(1-p)*(r+1)*(N-r))/n
            a, b, c, e = [mat[i][j] for mat in effects]
            assert abs(a+b+c+e-d) < TOL
            assert abs(c+e-initial) < TOL
            assert abs(b+e-final) < TOL


def check_poles():
    n, p = 100, 0.0064
    effects = polar(n, p, n)
    check_block(n, p, n, effects)
    assert abs(effects[2][1][1]/n-0.00006186) < TOL
    assert effects[2][1][1]/n < p/n
    ket = [sqrt(comb(n, i)/2**n) for i in range(n+1)]
    change = sum(u*w*(effects[1][i][j]+effects[2][i][j])
                 for i, u in enumerate(ket) for j, w in enumerate(ket))
    assert abs(change-0.5) < TOL
    print(f"Polar rule at np=0.64, one-excitation minority {effects[2][1][1]/n:.8f}, "
          f"coherent change probability {change:.8f}.")


def check_mixture(n, p, a, levels):
    """Test a particular finite choice independently of the existence proof."""
    sectors = []
    shortfall = [p*k/n for k in range(n+1)]
    reserve = [0.]*(n+1)
    for N in range(0, n+1, 2):
        x = N/n
        terms = []
        spectral = max(0, min(1, (2*a-x)/a))
        outer = max(0, min(1, (x-0.90)/0.05))
        middle = 1-spectral-outer
        if spectral:
            terms.append((spectral, joint["low_spin"](n, p, N//2)))
        if middle:
            terms.append((middle, interior(n, p, N, levels)))
        if outer:
            terms.append((outer, polar(n, p, N)))
        effects = [zeros(N+1) for _ in range(4)]
        for weight, mats in terms:
            for out, original in zip(effects, mats):
                for i, row in enumerate(original):
                    for j, value in enumerate(row):
                        out[i][j] += weight*value
        start = (n-N)//2
        mult = comb(n, start)-(comb(n, start-1) if start else 0)
        sectors.append((N, start, mult, effects))
        for r in range(N+1):
            k = start+r
            weight = mult/comb(n, k)
            shortfall[k] -= weight*effects[2][r][r]
            reserve[k] += weight*start/n

    fill = []
    for k, value in enumerate(shortfall):
        assert -TOL <= value <= p*min(k, n-k)/n+TOL, (k, value)
        ratio = value/reserve[k] if reserve[k] else 0
        assert -TOL <= ratio <= 1.5*p+TOL
        fill.append(ratio)
    averages = [[0.]*(n+1) for _ in range(4)]
    for N, start, mult, effects in sectors:
        for matrix, average, sign in zip(effects, averages, (-1, 1, 1, -1)):
            for r in range(N+1):
                k = start+r
                matrix[r][r] += sign*fill[k]*start/n
                average[k] += matrix[r][r]*mult/comb(n, k)
        check_block(n, p, N, effects)
    error = 0.
    for k in range(n+1):
        u = k/n
        target = ((1-u)*(1-p), (1-u)*p, u*p, u*(1-p))
        for average, wanted in zip(averages, target):
            error = max(error, abs(average[k]-wanted))
    assert error < TOL
    print(f"Three-branch assembly at n={n}, np={n*p:g}, {len(sectors)} spins, "
          f"maximum TPM residual {error:.3g}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled.")
    check_limit()
    check_poles()
    check_mixture(100, .008, .25, 4)
