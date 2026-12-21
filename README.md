# How many Fock levels preserve squeezing?

**A simulation can approach perfect state fidelity while its predicted noise diverges.** The ideal squeezed noise goes to zero in the very same limit. An abrupt end to the photon ladder reflects a small wave whose alternating signs spoil the cancellation that produces squeezing.

A fixed change of the couplings in the upper half of the ladder removes the extra cost of this reflection. Both results hold for single-mode squeezed vacuum and for the position difference of a two-mode squeezed pair.

[Scientific account](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Reproduction](verification/README.md)

## The simulation with better fidelity gives the worse prediction

Start in the vacuum. Keep $`N=2048`$ even Fock levels, from zero to 4,094 photons. Choose gain $`r=\tfrac12\ln(819.2)`$, about 3.354. The ideal variance along the squeezed axis is $`e^{-2r}=10/8192`$ in vacuum units.

| Single-mode evolution | Fidelity | Variance divided by ideal |
|---|---:|---:|
| Abrupt cutoff | 0.99998453 | 96.37164 |
| Cubic taper | 0.99996240 | 1.00246 |

Fidelity is the squared overlap with the **infinite** target. The variance is measured with the same physical quadrature in both rows. These are [reproducible calculations](verification/README.md) for noiseless dynamics. The cutoff alone accounts for the discrepancy.

## What sets the cost?

Count consecutive **pair levels**. One level holds a basis state with $`2j`$ photons in one mode or $`j`$ photons in each of two modes. At fixed nonzero error tolerances below one and increasing gain $`r`$, the required dimensions are

| Requirement | Number of levels |
|---|---:|
| Abrupt cutoff, final fidelity alone | $`\Theta(e^{2r})`$ |
| Abrupt cutoff, relative variance accuracy | $`\sim r e^{2r}`$ |
| Taper, both tests throughout evolution | $`\Theta(e^{2r})`$ |

The [hard-boundary theorem](science/hard-boundary.md) gives the transition profile and the next terms in the required cutoff. Its key step is to compute how much amplitude returns from the last link.

The [cubic taper](science/taper.md) keeps every link in the lower half unchanged. On the upper links, it multiplies the original coupling by $`1-3s^2+2s^3`$, with $`s`$ increasing linearly from zero to one. The generator is fixed for the entire run. Measuring the original oscillator after this evolution gives a uniform guarantee from the vacuum through the requested gain.

For $`r\ge1`$ and $`0\lt\epsilon\le1/2`$, requiring infidelity and absolute relative variance error both at most $`\epsilon`$ costs

```math
\Theta\!\left(e^{2r}[1+\ln(1/\epsilon)]\right)
```

levels. The taper achieves this order. The lower bound already holds at the endpoint for any state supported on the same ladder.

## Read or reproduce

- [Derive the measured variance](science/model.md) from the physical quadratures. The missing transition at the top still contributes to the second moment.
- [Follow the proofs](science/README.md) or [start with Gaussian optics](learning/README.md).
- [Check the numbers](verification/README.md) with NumPy and SciPy.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The resource is ladder dimension under a specified oscillator embedding. The construction assumes exact control of the modified couplings. Noise, measurement cost and digital gate complexity are outside these guarantees.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
