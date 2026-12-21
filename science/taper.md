# A static taper restores the optimal level count

[Overview](../README.md) · [Model and observables](model.md) · [Hard boundary](hard-boundary.md)

The abrupt boundary reflects a small amplitude with alternating signs. The physical squeezed quadrature takes a weighted difference of adjacent amplitudes, so it is unusually sensitive to that reflection. We can instead reduce the couplings gradually in the upper half of the ladder. The modification is fixed once the dimension is chosen. The observable stays the same.

## Construction and guarantee

Use $`a=1/2`$ for the single-mode even sector or $`a=1`$ for two-mode pairs. Retain the first $`N`$ states of the [pair ladder](model.md), start in the vacuum, and replace each coupling $`b_j=\sqrt{(j+1)(j+a)}`$ by

```math
\begin{aligned}
s_j &= \min\{1,\max\{0,2(j+1)/N-1\}\},\\
h_j &= 1-3s_j^2+2s_j^3,\\
\widetilde b_j &= b_j h_j .
\end{aligned}
```

The links with $`j+1\le N/2`$ are unchanged. The last link to the exterior vanishes. No coupling increases. Evolve by the real skew-symmetric recurrence

```math
w'_j=\widetilde b_{j-1}w_{j-1}-\widetilde b_j w_{j+1},
```

taking the term at index $`-1`$ to be zero. Extend the output $`w`$ by zeros and evaluate **the original physical variance** $`V`$. Let $`v`$ be the ideal infinite state and $`F(t)=|\langle v(t),w(t)\rangle|^2`$.

**Theorem.** For $`N\ge12`$, $`r\ge0`$ and $`z=4N e^{-2r}\ge1`$, there are absolute constants $`C,c\gt0`$ such that

```math
\sup_{0\le t\le r}
\left(1-F(t)+\left|e^{2t}V(w(t))-1\right|\right)
\le C e^{-c z}.
```

Thus $`O_\epsilon(e^{2r})`$ levels suffice at fixed relative variance error and fixed infidelity. The [hard boundary](hard-boundary.md) needs an extra factor of order $`r`$ for the variance. We prove below that the tapered construction also has the optimal **order** of dependence on precision when both tests are required.

The resource here is the number of retained Fock levels. The construction requires control of the upper couplings and uses no postselection. It does not price digital compilation, coupling precision or measurements.

## 1. Keep the physical difference in the error norm

Write an amplitude vector as $`x_j=\sqrt{c_j}f_j`$ with

```math
c_j=\frac{(a)_j}{j!},\qquad
m_j=\frac{j+a}{a}c_j,\qquad
(Df)_j=f_j-f_{j+1}.
```

Here $`(a)_j`$ is the rising factorial. For a positive weight $`p`$, write $`\|f\|_p^2=\sum_{j\ge0}p_j|f_j|^2`$. The identity $`(j+1)c_{j+1}=(j+a)c_j`$ gives

```math
\|x\|_2=\|f\|_c,\qquad
V(x)=\|Df\|_m^2.
```

In particular, $`D`$ includes the last difference against zero for a finite state. We propagate the combined norm

```math
E_N(f)=\|f\|_c+\sqrt{N}\,\|Df\|_m .
```

The factor $`\sqrt N`$ matches the scale of the desired root mean square noise when $`e^{2t}`$ is of order $`N`$. A state norm estimate alone would lose this control.

## 2. Stability of the tapered evolution

In the rescaled coordinates the generator is

```math
(L_h f)_j=j h_{j-1} f_{j-1}-(j+a)h_j f_{j+1}.
```

It preserves the $`c`$-weighted norm under evolution by skew symmetry. On the full half-line it is finite rank, since $`h_j=0`$ for $`j\ge N-1`$. Extend the profile to $`h_{-1}=1`$. The clipped cubic has a continuous, Lipschitz first derivative, including at both joins. Consequently,

```math
\begin{aligned}
|h_{j+1}-h_j|&\le C/N,\\
|h_{j-1}-2h_j+h_{j+1}|&\le C/N^2.
\end{aligned}
```

Below, constants may change between bounds and are independent of time and dimension. Write $`d=Df`$ for a solution of $`f'=L_h f`$. Subtraction at adjacent sites gives

```math
\begin{aligned}
d'_j={}&j h_{j-1}d_{j-1}-(j+1+a)h_{j+1}d_{j+1}\\
       &+B_j d_j+R_j f_j,\\
B_j={}&(j+a)h_j-(j+1+a)h_{j+1},\\
R_j={}&j(h_{j-1}-2h_j+h_{j+1})\\
       &+(1+a)(h_{j+1}-h_j).
\end{aligned}
```

Thus $`|B_j|\le C`$ and $`|R_j|\le C/N`$, with $`R_j=0`$ for $`j\ge N`$. This also gives $`\|Rf\|_m\le C N^{-1/2}\|f\|_c`$ because $`m_j/c_j\le C N`$ on the support of $`R`$.

The two off-diagonal terms look large. In the derivative of $`\|d\|_m^2/2`$ the terms from the edge $`(j,j+1)`$ combine, by $`(j+1)m_{j+1}=(j+1+a)m_j`$, to give

```math
m_j(j+1+a)(h_j-h_{j+1})
\,\mathrm{Re}(\overline{d_j}d_{j+1}).
```

The factor $`(j+1+a)|h_j-h_{j+1}|`$ is bounded and $`m_j\le m_{j+1}`$. Summing and using Cauchy–Schwarz gives

```math
\frac{d}{dt}\|d\|_m
\le C\|d\|_m+C N^{-1/2}\|f\|_c .
```

At zero norm use the upper right derivative. Combining with norm preservation and integrating gives

```math
E_N(e^{t L_h}f)\le e^{C t}E_N(f),\qquad t\ge0 .
```

All differentiated sums in this step have only finitely many varying terms. The unchanged exterior remains part of the norm.

## 3. The forcing is small in both norms

Let $`q=\tanh t`$, $`y=1-q^2=\mathrm{sech}^2 t`$ and $`z_t=4N e^{-2t}`$. The exact infinite solution in the rescaled coordinates is $`g_j=y^{a/2}q^j`$. It satisfies $`g'=L_1 g`$, where $`L_1`$ uses the constant profile one. The rescaled error $`e_j=w_j/\sqrt{c_j}-g_j`$ obeys

```math
e'=L_h e+T,\qquad
T=(L_h-L_1)g,\qquad e(0)=0 .
```

For finite time intervals the geometric decay of $`g`$ allows differentiation in both weighted norms. Put $`\delta_j=h_j-1`$. Factoring out $`q^{j-1}`$ for $`j\ge1`$ gives

```math
\begin{aligned}
T_j&=y^{a/2}q^{j-1}U_j,\\
U_j&=j(\delta_{j-1}-\delta_j)
      +jy\delta_j-aq^2\delta_j .
\end{aligned}
```

The term $`T_0`$ vanishes. This factorization never divides by $`q`$ at the initial time. The first and second difference bounds on $`h`$ imply

```math
|U_j|\le C(1+jy),\qquad
|U_{j+1}-U_j|\le C(N^{-1}+y).
```

Indeed, differencing the first term in $`U_j`$ costs one first difference and $`j`$ times a second difference. Wherever the profile varies, $`j\le N`$. Differencing $`j y\delta_j`$ costs at most $`C y`$, including the constant exterior. Since $`1-q\le y`$, this yields

```math
|(DT)_j|
\le C y^{a/2}q^{j-1}(N^{-1}+y)(1+jy).
```

Both $`T_j`$ and $`(DT)_j`$ vanish for $`j\lt N/4`$ when $`N\ge12`$. For the remaining indices use

```math
\begin{aligned}
q^{2j-2}&\le e^{-jy/2},\\
N(m_j/c_j)(N^{-1}+y)^2&\le C(1+jy)^2 .
\end{aligned}
```

The second inequality uses $`Ny\ge z_t/4\ge1/4`$ and $`j\ge N/4`$. The first follows from $`(1-y)^{j-1}\le e^{-(j-1)y}`$. We conclude that

```math
\begin{aligned}
E_N(T)^2
&\le C y^a\sum_{j\ge N/4}
       c_j (1+jy)^4 e^{-jy/2}\\
&\le C e^{-Ny/32} y^a
       \sum_{j\ge0}c_j e^{-jy/8}\\
&\le C e^{-Ny/32}.
\end{aligned}
```

For the middle step, absorb the polynomial into $`e^{-jy/4}`$ and use $`j\ge N/4`$ on one more factor $`e^{-jy/8}`$. The last sum equals $`(1-e^{-y/8})^{-a}`$ by the binomial series. In particular $`E_N(T(t))\le C e^{-c z_t}`$.

## 4. Uniform accuracy over the whole evolution

The stability factor in Step 2 can grow over a long interval, but the forcing was exponentially smaller at earlier times. Duhamel's formula and $`\xi=4N e^{-2s}`$ give

```math
\begin{aligned}
E_N(e(t))
&\le C\int_0^t e^{C(t-s)} e^{-c z_s}\,ds\\
&=\frac C2\int_{z_t}^{4N}
   (\xi/z_t)^{C/2} e^{-c\xi}\frac{d\xi}{\xi}\\
&\le C' e^{-c' z_t}.
\end{aligned}
```

Here $`z_t\ge1`$ makes the last bound uniform. The reverse triangle inequality in the physical difference norm, together with $`\sqrt{V(v(t))}=e^{-t}`$, now gives

```math
\left|e^t\sqrt{V(w(t))}-1\right|
\le \frac{2}{\sqrt{z_t}} E_N(e(t)).
```

If $`|A-1|\le d`$, then $`|A^2-1|\le d(2+d)`$. Applying this to the scaled root mean square bounds the relative variance error. For normalized states, $`1-F(t)\le\|w(t)-v(t)\|_2^2\le E_N(e(t))^2`$. Since $`z_t\ge z`$ throughout $`[0,r]`$, the theorem follows.

## 5. A lower bound for every state on the same ladder

Even an arbitrary choice of final state cannot improve the order of the required dimension. For normalized amplitudes $`x_j=\sqrt{c_j}f_j`$ supported on $`0,\ldots,N-1`$, we have $`f_N=0`$. Write $`f_j`$ as the sum of differences from $`j`$ through $`N-1`$. Cauchy–Schwarz gives

```math
|f_j|^2\le V(x)\sum_{k=j}^{N-1}\frac1{m_k}.
```

The recurrence for $`c_j`$ gives $`m_0=c_0=1`$ and $`m_k-m_{k-1}=c_k`$ for $`k\ge1`$. Interchanging the sums therefore yields

```math
\begin{aligned}
1=\sum_{j=0}^{N-1} c_j|f_j|^2
&\le V(x)\sum_{k=0}^{N-1}
   \frac{\sum_{j=0}^k c_j}{m_k}\\
&=N V(x).
\end{aligned}
```

Thus $`V(x)\le(1+\epsilon)e^{-2r}`$ requires $`N\ge e^{2r}/(1+\epsilon)`$. This bound alone proves the fixed-accuracy order.

**Joint precision.** For $`r\ge1`$ and $`0\lt\epsilon\le1/2`$, the minimum number of levels for both relative variance error and infidelity at most $`\epsilon`$ has order

```math
\Theta\!\left(e^{2r}(1+\ln(1/\epsilon))\right).
```

The upper bound holds for the whole trajectory by the theorem. For the lower bound it suffices to test the endpoint. Cauchy–Schwarz bounds squared overlap by the mass of the ideal state retained in the ladder. With $`y=\mathrm{sech}^2 r\lt1/2`$,

```math
1-F(r)\ge y^a\sum_{j=N}^{\infty} c_j(1-y)^j .
```

For the two values of $`a`$, $`c_j\ge c(j+1)^{a-1}`$ by the central binomial estimate for $`a=1/2`$ and equality with one for $`a=1`$. Retain only $`N\le j\le N+\lfloor1/y\rfloor`$. There are at least $`1/y`$ terms, and $`(1-y)^j\ge e^{-2yj}`$ there. Consequently,

```math
1-F(r)\ge c(2+Ny)^{a-1}e^{-2Ny}
          \ge c' e^{-3Ny}.
```

Since $`y\le4e^{-2r}`$, this supplies the logarithmic factor for small $`\epsilon`$. The variance bound covers the remaining tolerance range. The two lower bounds extend to mixtures by linearity of the second moment and overlap with a pure target. This comparison concerns the specified physical ladder and observable, with no restriction on how a state inside it is prepared.
