"""Finite algebra and vacuum evolution for both physical ladders."""

from fractions import Fraction as Q
from math import exp, factorial, gamma, log

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import betainc, gammaincc


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def physical_gram(n, single):
    """Apply the full oscillator quadrature to each input column in integer bases.

    The monomial basis |m)=(a†)^m|0> has norm squared m!. The lowering and
    raising coefficients are m and 1. Remove the global phase from P, or
    account for the 1/sqrt(2) of (X1-X2)/sqrt(2) after taking the Gram.
    """
    rows = {}

    def add(index, j, value):
        rows.setdefault(index, np.zeros(n, dtype=object))[j] += value

    for j in range(n):
        if single:
            scale = Q(1, 2**j * factorial(j))
            if j:
                add((2*j - 1,), j, 2*j * scale)
            add((2*j + 1,), j, -scale)
        else:
            scale = Q(1, factorial(j))
            if j:
                add((j - 1, j), j, j * scale)
                add((j, j - 1), j, -j * scale)
            add((j + 1, j), j, scale)
            add((j, j + 1), j, -scale)

    gram = np.zeros((n, n), dtype=object)
    for index, row in rows.items():
        weight = Q(1, 1 if single else 2)
        for m in index:
            weight *= factorial(m)
        gram += weight * np.outer(row, row)
    return gram


def exact_checks(n, a):
    """Rational matrix identities on x_j = sqrt(c_j) f_j."""
    c = [Q(1)]
    for j in range(1, n):
        c.append(c[-1] * (j - 1 + a) / j)
    m = [(j + a) * c[j] / a for j in range(n)]
    require(all(m[j] == sum(c[:j+1]) for j in range(n)), "weight identity")
    d = np.eye(n, dtype=object) - np.eye(n, k=1, dtype=object)
    gram = d.T @ np.diag(m) @ d
    require(np.array_equal(gram, physical_gram(n, a == Q(1, 2))), "quadrature")

    def generator(h):
        matrix = np.zeros_like(gram)
        for j in range(n-1):
            matrix[j+1, j] = (j+1)*h(j)
            matrix[j, j+1] = -(j+a)*h(j)
        return matrix

    hard = generator(lambda j: Q(1))
    flux = np.zeros_like(gram)
    flux[-1, -1] = 2*n*(n - 1 + a)*c[-1]/a
    require(np.array_equal(hard.T @ gram + gram @ hard + 2*gram, flux), "flux")

    def taper(j):
        s = min(Q(1), max(Q(0), Q(2*(j+1), n) - 1))
        return (1 - s)**2 * (1 + 2*s)

    soft = generator(taper)
    drift = np.zeros_like(gram)
    source = np.zeros_like(gram)
    for j in range(n):
        left, here, right = taper(j-1), taper(j), taper(j+1)
        if j:
            drift[j, j-1] = j*left
        if j+1 < n:
            drift[j, j+1] = -(j+1+a)*right
        drift[j, j] = (j+a)*here - (j+1+a)*right
        source[j, j] = j*(left - 2*here + right) + (1+a)*(right - here)
    require(np.array_equal(d @ soft, drift @ d + source), "gradient identity")


def chain(n, a, tapered):
    k = np.arange(1., n)
    links = np.sqrt(k*(k - 1 + a))
    if tapered:
        s = np.clip(2*k/n - 1, 0, 1)
        links *= 1 - 3*s*s + 2*s**3
    return diags([links, -links], [-1, 1], format="csr")


def diagnostics(u, a, t):
    """Full-state overlap, physical variance ratio and stable overlap deficit."""
    n = len(u)
    j = np.arange(n)
    q = np.tanh(t)
    c = np.cumprod(np.r_[1., (j[:-1]+a)/(j[:-1]+1)])
    v = np.sqrt(c) * np.cosh(t)**(-a) * q**j
    tail = betainc(n, a, q*q)
    deficit = (tail + np.sum((u-v)**2))/2
    assert_allclose([u @ u, v @ v + tail, u @ v + deficit], 1, rtol=0, atol=2e-10)
    diff = np.sqrt(j+a)*u - np.sqrt(j+1)*np.r_[u[1:], 0.]
    variance = diff @ diff / a
    require(n*variance >= 1-2e-10, "finite-support lower bound")
    return (u @ v)**2, exp(2*t)*variance, deficit


def trajectory(n, a, tapered):
    """Compare sparse propagation to a phase-rotated Jacobi eigensystem."""
    mat = chain(n, a, tapered)
    tmax = log(4*n/10)/2
    times = np.linspace(0, tmax, 17)
    vac = np.zeros(n)
    vac[0] = 1
    states = expm_multiply(mat, vac, start=0, stop=tmax, num=len(times))
    vals, vecs = eigh_tridiagonal(np.zeros(n), mat.diagonal(-1))
    spectral = (np.exp(-1j*np.outer(times, vals))*vecs[0]) @ vecs.T
    spectral *= (1j)**np.arange(n)
    assert_allclose(states, spectral, atol=2e-11, rtol=0)
    values = [diagnostics(u, a, t) for u, t in zip(states, times)]
    fidelity, ratio, _ = np.array(values).T
    if tapered:
        require(np.max(1-fidelity + abs(ratio-1)) < .01, "taper trajectory")
    else:
        require(np.min(np.diff(ratio)) >= -2e-10, "abrupt monotonicity")


def endpoint(n, a, z, tapered=False):
    t = log(4*n/z)/2
    vac = np.zeros(n)
    vac[0] = 1
    return diagnostics(expm_multiply(t*chain(n, a, tapered), vac), a, t)


def window(n, a):
    z = 2*log(n) + (a-2)*log(log(n)) + 1.8
    _, ratio, deficit = endpoint(n, a, z)
    # Shift the integral to avoid cancellation at negative gamma parameters.
    integral, _ = quad(lambda y: (z+y)**(a-2)*exp(-y), 0, np.inf,
                       epsabs=1e-14, epsrel=1e-12)
    predicted = 16*n*n*exp(-z)*integral/gamma(a+1)
    return abs((ratio-1)/predicted - 1), abs(deficit/gammaincc(a, z) - 1)


def main():
    # Fix the norm estimator's random choices in SciPy's exponential action.
    np.random.seed(42)
    for a in (Q(1, 2), Q(1)):
        for n in (1, 2, 5, 12, 13):
            exact_checks(n, a)
    print("PASS exact quadratures, boundary flux, weights and cubic differences")
    for a in (0.5, 1.0):
        for n in (12, 31, 64, 127):
            for tapered in (False, True):
                trajectory(n, a, tapered)
    print("PASS 16 trajectories, 17 times per trajectory")
    for a in (0.5, 1.0):
        print(f"a={a:g}  z=(log N)/2  abrupt evolution")
        prior_f, prior_v = 0, 1
        for n in (128, 256, 512):
            z = log(n)/2
            fidelity, ratio, _ = endpoint(n, a, z)
            variance = ratio*z/(4*n)
            print(f"  N={n:4d}  F={fidelity:.7f}  V={variance:.5f}")
            require(fidelity > prior_f and variance > prior_v, "reflection example")
            prior_f, prior_v = fidelity, variance
        errors = np.array([window(n, a) for n in (128, 512, 2048)])
        print(f"a={a:g}  relative discrepancies (variance excess, overlap deficit)")
        for n, pair in zip((128, 512, 2048), errors):
            print(f"  N={n:4d}  {pair[0]:.6g}  {pair[1]:.6g}")
        require(np.all(errors[1:] < errors[:-1]), "window comparison")
        require(np.max(errors[-1]) < .01, "large-N discrepancy")
        for tapered in (False, True):
            fidelity, ratio, _ = endpoint(2048, a, 10, tapered)
            name = "cubic" if tapered else "abrupt"
            print(f"  z=10  N=2048  {name:6s}  F={fidelity:.9f}  ratio={ratio:.7f}")
            require(fidelity > .9997, "fidelity")
            if tapered:
                require(abs(ratio-1) < .007, "taper variance")
            else:
                require(ratio > 90, "abrupt variance")
            if a == 0.5:
                target = ((.99996239844, 1.002464685) if tapered
                          else (.99998453144, 96.37164448))
                assert_allclose([fidelity, ratio], target, rtol=2e-8, atol=0)
    print("PASS crossover and fixed-cutoff examples")


if __name__ == "__main__":
    main()
