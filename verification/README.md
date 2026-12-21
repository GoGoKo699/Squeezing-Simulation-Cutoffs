# Reproduce the squeezing checks

[Overview](../README.md) · [Physical model](../science/model.md) · [Abrupt boundary](../science/hard-boundary.md) · [Cubic taper](../science/taper.md)

Run from the repository root with Python 3.10 or later in a clean environment.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The calculation uses only NumPy and SciPy. A tested combination is Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The script reads no datasets and writes no result files. A successful run ends with `PASS crossover and fixed-cutoff examples`.

## A direct comparison

At N = 2,048 and z = 10 the ideal variance in vacuum units is 10/8,192. The ratio in the table divides each physical variance by that same target. F is squared overlap with the infinite state. Last digits may vary.

| Ladder | Boundary | F | Variance ratio |
|---|---|---:|---:|
| Single mode | Abrupt | 0.999984531 | 96.3716445 |
| Single mode | Cubic | 0.999962398 | 1.0024647 |
| Two modes | Abrupt | 0.999909424 | 279.3624549 |
| Two modes | Cubic | 0.999804303 | 1.0062838 |

In both cases the abrupt simulation has higher fidelity and much worse variance. Both simulations start in the vacuum. Only the generator changes.

## What the checks cover

1. **Exact identities.** For each ladder at N = 1, 2, 5, 12 and 13, rational matrix arithmetic checks the boundary flux, the cubic difference equation and the weight sum used in the dimension bound. An independent calculation applies the one-mode momentum or the normalized two-mode position difference to every input column. It keeps all outgoing states, including the top transition. Its Gram matrix must equal the physical difference form. Unnormalized Fock monomials give integer ladder coefficients and factorial weights.
2. **Dynamics.** For N = 12, 31, 64 and 127, the script samples 17 times from zero through the time at z = 10 for both ladders and both boundaries. It compares a sparse matrix exponential with diagonalization of a real symmetric tridiagonal matrix after a phase rotation. Maximum absolute amplitude disagreement must stay below 2 × 10⁻¹¹. It checks monotonicity of the abrupt variance ratio up to roundoff and requires the sum of infidelity and absolute relative variance error to stay below 0.01 at all sampled taper times.
3. **Reflection.** Along z = (ln N)/2 for N = 128, 256 and 512, both F and the actual abrupt variance increase. For one mode F rises from 0.94583 to 0.97520 while the variance rises from 21.81 to 41.26 vacuum units.
4. **Transition.** Take z = 2 ln N + (a − 2) ln ln N + 1.8 for N = 128, 512 and 2,048. The script compares the variance ratio minus one and the overlap deficit 1 − √F with the two incomplete gamma estimates in the [abrupt-boundary theorem](../science/hard-boundary.md). The relative discrepancies decrease on this grid and end below 0.004 for both ladders. The test allows 0.01. To resolve a tiny overlap deficit, the calculation adds the discarded negative-binomial tail to the squared error on the retained sites and divides by two.

These finite checks can detect a missing physical transition, a sign or normalization error, or a wrong numerical scale. The proofs establish the uniform time bounds and asymptotic laws. The tests make no hardware or circuit-cost claim.
