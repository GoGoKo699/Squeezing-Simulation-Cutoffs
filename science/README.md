# The physics of a finite squeezing simulation

[Overview](../README.md) · [Related work](../references/README.md) · [Reproduce the checks](../verification/README.md)

A small missing probability can be harmless for the overlap and disastrous for a difference of amplitudes. Here the mechanism is especially visible because a pair of adjacent photon amplitudes feeds the same output of a quadrature measurement. In the ideal state the two contributions almost cancel. The abrupt generator reflects a component with the opposite pattern of signs.

## Route through the results

1. **[What the detector sees](model.md).** Set the pump phase, choose the squeezed quadrature and derive its weighted difference form. Distinguish projecting a known target from evolving a finite generator.
2. **[What a sharp boundary does](hard-boundary.md).** A commutator identifies the accumulated noise with an integral over the population at the last site. The reflected wave doubles the incident amplitude there to leading order. Bounding the residual of that wave gives sharp laws for the variance and the fidelity in the same limit.
3. **[How to change the dynamics](taper.md).** Attenuate a fixed set of upper links. Propagate the error in a norm that includes the physical difference. A telescoping sum and the discarded ideal probability give dimension lower bounds, independent of the preparation method.

The third proof uses the model directly. It does not assume that the reflected-wave approximation remains valid after the couplings change.

## Reading the crossover

Let $`z=4Ne^{-2r}`$. The mean pair number grows like $`a e^{2r}/4`$, with $`a=1/2`$ or $`1`$. Keeping $`z`$ fixed at a large value therefore leaves a small but persistent tail beyond the boundary. The abrupt simulation loses little fidelity, yet its variance relative to the target grows quadratically in $`N`$ at fixed $`z`$.

To keep that ratio bounded one needs $`z`$ near or above $`2\ln N+(a-2)\ln\ln N`$. There is a wide interval below this scale where fidelity already tends to one. For example, at $`z=(\ln N)/2`$ the ideal variance tends to zero but the actual variance eventually exceeds any fixed number of vacuum units. This conclusion is about the physical variance itself, even before division by a shrinking reference.

## What can be checked in a finite calculation?

In a numerical sweep, compare **both** diagnostics at the same gain and dimension. For the abrupt ladder, the exact boundary identity also supplies a continuous-time check on the sign of the relative error. It makes the endpoint the worst time for that error. The taper has a separate uniform estimate and need not obey the same monotonicity. The [verification suite](../verification/README.md) tests each prediction within its own scope.

A factor of order $`r`$ in the dimension corresponds to an additive order $`\log_2 r`$ in binary register width. The theorem alone says nothing about savings in execution time. A different oscillator encoding, approximation of the couplings or noisy evolution calls for a new error analysis.
