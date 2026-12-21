# Which noise does the simulation predict?

[Results](../README.md) · [Reading guide](README.md) · [Reflection](hard-boundary.md) · [Cubic taper](taper.md)

A homodyne measurement samples a field quadrature. Squeezing means that its variance along a prescribed axis falls below the vacuum variance. The comparison becomes increasingly demanding because the target variance itself shrinks exponentially. A small absolute error can change the number of decibels of squeezing by a large amount.

## Two physical experiments, one ladder

Use annihilation operators $`A,B`$ for independent oscillators with unit canonical commutators. Set

```math
X_A=A+A^\dagger,\qquad P_A=(A-A^\dagger)/i.
```

Both have variance one on vacuum. Fix the pump phase so the amplitudes below are positive in the ideal state. Start in vacuum and evolve for dimensionless gain $`t`$ by $`\exp(tG)`$. The generator $`G`$ is skew-adjoint. In units with $`\hbar=1`$, the Hamiltonian is $`iG`$.

| Setting | Ladder site $`j`$ | Generator $`G`$ | Observable $`Q`$ |
|---|---|---|---|
| One mode | $`\lvert 2j\rangle`$ | $`(A^{\dagger 2}-A^2)/2`$ | $`P_A`$ |
| Two modes | $`\lvert j,j\rangle`$ | $`A^\dagger B^\dagger-AB`$ | $`(X_A-X_B)/\sqrt2`$ |

The first generator preserves photon-number parity. The second preserves photon-number difference. The paired two-mode vacuum develops Einstein–Podolsky–Rosen correlations. A difference of positions then has less noise than either position on its own. The factor $`1/\sqrt2`$ gives the difference unit vacuum variance.

Use $`a=1/2`$ in the first row and $`a=1`$ in the second. This letter is a scalar. Acting on the basis above gives the same equation for the ideal amplitudes $`v_j`$ in either case,

```math
\begin{aligned}
 b_j&=\sqrt{(j+1)(j+a)},\\
 \dot v_j&=b_{j-1}v_{j-1}-b_jv_{j+1}.
\end{aligned}
```

The missing negative-index term is zero. For instance, the one-mode raising coefficient is $`\sqrt{(2j+1)(2j+2)}/2`$. The two-mode coefficient is $`j+1`$.

Define $`c_0=1`$ and $`c_{j+1}/c_j=(j+a)/(j+1)`$. The exact solution is

```math
v_j(t)=\sqrt{c_j}\,(\cosh t)^{-a}(\tanh t)^j.
```

Substitution verifies the equation and vacuum initial value. The identity $`\sum_j c_j x^j=(1-x)^{-a}`$ for $`|x|\lt 1`$ gives normalization and, by differentiation, mean pair number $`a\sinh^2 t`$. For any finite interval the differentiated sums converge by geometric decay. This is the usual squeezed vacuum in the [specified phase convention](../learning/README.md).

## Measure the oscillator after embedding the state

For a normalized ladder state $`x`$, let $`V(x)`$ be the variance of $`Q`$. The first moment vanishes because $`Q`$ maps the ladder to its orthogonal complement. The norm squared of $`Qx`$ gives

```math
V(x)=\frac1a\sum_{j\ge0}
 \left|\sqrt{j+a}\,x_j-\sqrt{j+1}\,x_{j+1}\right|^2.
```

* In one mode, the coefficient of $`\lvert 2j+1\rangle`$ has magnitude $`|\sqrt{2j+1}\,x_j-\sqrt{2j+2}\,x_{j+1}|`$.
* In two modes, $`\lvert j+1,j\rangle`$ and $`\lvert j,j+1\rangle`$ have opposite amplitudes of magnitude $`\sqrt{(j+1)/2}\,|x_j-x_{j+1}|`$. Their probabilities add.

An $`N`$-level state has $`x_j=0`$ for $`j\ge N`$. Its last term in the sum still contributes $`(N-1+a)|x_{N-1}|^2/a`$. For the projector $`\Pi_N`$ onto those sites, the measurement uses $`\Pi_N Q^2\Pi_N`$. Squaring $`\Pi_N Q\Pi_N`$ would return zero, even in the vacuum. Equivalently, one can evaluate the displayed form entirely on the retained amplitudes, with the final term included.

For the ideal state, the adjacent terms in the difference have ratio $`\tanh t`$. Summing gives

```math
V(v(t))=(1-\tanh t)^2\cosh^2 t=e^{-2t}.
```

In particular, the small signal comes from cancellation. An alternating component disrupts it. This is why the difference norm matters in both proofs.

## Three ways to use the same dimension

Let $`r`$ be the final gain. At each $`0\le t\le r`$ compare the simulated output with the same infinite target, without renormalizing the target inside the ladder.

```math
F(t)=|\langle v(t),x(t)\rangle|^2,\quad
D(t)=e^{2t}V(x(t))-1 .
```

The two errors are $`1-F`$ and $`|D|`$. Both are dimensionless. A positive $`D`$ means excess noise. The squeezed axis is fixed in advance. No fit over phase or over the gain is allowed.

1. **Project the answer.** The normalized projection maximizes fidelity at one time by Cauchy–Schwarz. Its fidelity equals the retained probability. This benchmark presumes knowledge of the answer.
2. **Cut the generator.** Exponentiate the first $`N`$ rows and columns of $`G`$. The last transition to the exterior is absent. This unitary dynamics reflects amplitude back into the retained states. Its [cutoff law](hard-boundary.md) differs from projection.
3. **Taper the generator.** Use [fixed cubic weights](taper.md) on the upper links, then evolve from the same vacuum. Change neither the measuring operator nor the target.

The resource is the number of consecutive pair levels. The maximum photon number is $`2N-2`$ in one mode or $`N-1`$ per mode for pairs. Either invariant sector fits in $`\lceil\log_2 N\rceil`$ binary qubits as a state space. Both generators have norm of order $`N`$ by the size of their largest coupling and their row sums. The taper needs control over individual upper couplings. A level count does not measure the cost of implementing that control, synthesizing gates or estimating a small variance from samples. The results concern ideal evolution and the specified oscillator embedding.
