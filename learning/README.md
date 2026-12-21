# From ideal squeezing to a finite ladder

[Thirty milestones](milestones.md) · [Scientific account](../science/README.md) · [Results](../README.md)

How can a state look almost perfect and still give the wrong answer in a homodyne measurement? Begin with the cancellation that makes a quadrature quiet. Then examine what happens to that cancellation at the last retained photon level.

## A short route through the review

Use Christian Weedbrook et al., [*Gaussian Quantum Information*, arXiv:1110.3234v1](https://arxiv.org/abs/1110.3234v1). The section and equation numbers below refer to this version.

| Read | Carry into this problem |
|---|---|
| [II.A, Eqs. (3)–(6)](https://arxiv.org/pdf/1110.3234v1#page=5) | Number states, the action of creation and annihilation, and the two field quadratures. |
| [II.B.1](https://arxiv.org/pdf/1110.3234v1#page=6) | The vacuum covariance gives variance one along each axis. |
| [II.B.3, Eqs. (31)–(33)](https://arxiv.org/pdf/1110.3234v1#page=7) | Pair creation preserves parity. A quadrature scale factor becomes its square in the variance. |
| [II.B.7, Eqs. (41)–(43)](https://arxiv.org/pdf/1110.3234v1#page=8) | Matched occupations produce correlations between two modes. A joint quadrature can be quieter than either separate mode. |

## Translate the phases before comparing amplitudes

The review's q and p are X and P here. Its annihilation operators become A and B. The lowercase a in the [model](../science/model.md) is a scalar describing the ladder. The variable t is dimensionless gain and r is its final value. In both models the pump phase gives positive ideal pair amplitudes for positive gain.

**One mode.** Our generator reverses the sign of Eq. (31). This exchanges the axes in Eq. (32), so P has the reduced variance exp(−2t). The first pair amplitude starts as t/√2. Its sign checks which neighboring terms cancel when P acts.

**Two modes.** Equation (41) writes the coefficient of pair j with an alternating sign. A phase rotation by π of mode B multiplies its j-photon state by (−1)ʲ and removes that sign. The same rotation exchanges the position sum and difference. With positive pair amplitudes, the quiet combination is the difference (X_A − X_B)/√2. We use the vacuum normalization of Eq. (43) and fix the gain by the generator in the model. In particular the amplitude of the first pair starts as t.

These choices specify both the state and the measuring axes. A phase change applied to just one of them can turn a quiet signal into a noisy one.

## A two-level example

In one mode take a normalized superposition of the vacuum and the two-photon state, with real amplitudes u₀ and u₁. The measured momentum can take the vacuum up to one photon or the two-photon state down to one photon. Those two paths interfere. A third path goes from two to three photons and has no partner. The variance in vacuum units is

```math
V=(u_0-\sqrt{2}\,u_1)^2+3u_1^2.
```

Set u₀ = √(2/3) and u₁ = 1/√3. The first term vanishes exactly, yet the variance equals one. Dropping the three-photon output would predict zero. The simulation needs just two input amplitudes to evaluate both terms. This is the shortest example of the [physical difference formula](../science/model.md).

## What the finite problem adds

The review gives the Gaussian target. The finite state can depart from that family. Its overlap and its quadrature variance must be calculated separately.

1. **Find the error.** The [hard-boundary proof](../science/hard-boundary.md) connects noise to the history of the last-site population. Reflection introduces alternating signs and spoils the cancellation seen above. The overlap can approach one even as the variance diverges.
2. **Control the error.** The [taper proof](../science/taper.md) changes only the upper transition strengths. It follows both the amplitudes and their weighted differences through the evolution. The second estimate supplies the relative noise guarantee.
3. **Interpret the cost.** The same difference formula bounds what any state on this ladder can achieve. A separate bound from the omitted probability controls the cost of demanding high fidelity too. The [finite checks](../verification/README.md) illustrate both models, while the proofs establish the limiting laws.

For the physical comparison, follow M01–M11 in the [milestone map](milestones.md). For the transition and its remedy, continue with M12–M21 and M22–M30 respectively.
