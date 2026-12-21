# What the abrupt boundary reflects

[Overview](../README.md) · [Physical observables](model.md) · [Static taper](taper.md)

A tiny reflected wave can dominate the squeezed noise. The outgoing amplitudes have the same sign, so consecutive terms nearly cancel in the physical quadrature. Reflection reverses the sign on alternate sites. In that component the same terms add. An exact identity relates the resulting variance error to the population of the last retained site throughout the evolution.

## Result

Start from the vacuum and keep $`N`$ levels of the pair ladder. Use $`a=1/2`$ for one mode and $`a=1`$ for two modes. Write $`V`$ for the squeezed variance in vacuum units and $`F`$ for the squared overlap with the full ideal state. Define

```math
z=4N e^{-2r},\qquad D=e^{2r}V-1.
```

All logarithms are natural. Write $`\Gamma(p,z)=\int_z^\infty y^{p-1}e^{-y}\,dy`$ and $`Q_a(z)=\Gamma(a,z)/\Gamma(a)`$. A positive lower limit makes this integral finite even for $`p\le 0`$.

**Theorem.** For any fixed $`z_0,C\gt 0`$, as $`N\to\infty`$, uniformly over $`z_0\le z\le C\log N`$,

```math
\begin{aligned}
D&=\frac{16N^2}{\Gamma(a+1)}
       \Gamma(a-1,z)\,[1+o(1)],\\
1-\sqrt F&=Q_a(z)\,[1+o(1)].
\end{aligned}
```

The error in the second line is relative to the overlap deficit, even when it vanishes. For fixed $`z`$, the limiting fidelity is $`(1-Q_a(z))^2`$. For a normalized projection of the ideal state the corresponding limit is $`1-Q_a(z)`$. Evolving the finite generator creates a second contribution to the error.

At fixed $`s`$ in the transition window

```math
z=2\log N+(a-2)\log\log N+s,
```

the fidelity tends to one, while

```math
D\longrightarrow
\frac{2^{a+2}}{\Gamma(a+1)}e^{-s}.
```

For one mode the coefficient is $`8\sqrt{2/\pi}`$. The effect can be stronger still. Take $`z=\tfrac12\log N`$. Then $`F\to1`$ but

```math
V\sim\frac{4\sqrt N}{\Gamma(a+1)}z^{a-1}
\longrightarrow\infty.
```

The ideal variance $`z/(4N)`$ goes to zero. Both conclusions follow from $`\Gamma(p,z)\sim z^{p-1}e^{-z}`$ as $`z\to\infty`$, obtained by shifting the integration variable by $`z`$ and applying dominated convergence.

## 1. Exact contribution of the last site

At time $`t`$, let $`u`$ be the finite state with $`u_j(0)=\delta_{j0}`$. Set $`b_{-1}=0`$ and impose $`u_N=0`$. For $`0\le j\lt N`$,

```math
\begin{aligned}
b_j&=\sqrt{(j+1)(j+a)},\\
\dot u_j&=b_{j-1}u_{j-1}-b_j u_{j+1}.
\end{aligned}
```

The infinite solution $`v`$ has the same initial condition. With $`c_j=\Gamma(j+a)/[\Gamma(a)\Gamma(j+1)]`$,

```math
v_j(t)=\sqrt{c_j}\,(\cosh t)^{-a}(\tanh t)^j.
```

The ratio of consecutive coefficients verifies the recurrence. The binomial series gives unit norm. Below, $`u`$ is extended by zero outside the retained levels. The [physical second moment](model.md) is

```math
V=\frac1a\sum_{j=0}^{N-1}
\left|\sqrt{j+a}\,u_j-\sqrt{j+1}\,u_{j+1}\right|^2.
```

The term at $`j=N-1`$ is essential. The infinite sum gives $`e^{-2t}`$, since $`\sum_j(j+a)v_j^2=a\cosh^2 t`$.

Let $`K_+`$ raise each site below the last with weight $`b_j`$ and annihilate the last basis vector. Let $`K_-=K_+^\dagger`$, $`K_0`$ have diagonal $`j+a/2`$, and $`\Pi`$ project onto site $`N-1`$. Direct multiplication gives

```math
\begin{aligned}
\left[K_-,K_+\right]&=2K_0-b_{N-1}^2 \Pi,\\
aV&=\langle 2K_0-K_+-K_-\rangle_u.
\end{aligned}
```

The state generator is $`K_+-K_-`$. Commuting the second line with this generator and using $`[K_0,K_\pm]=\pm K_\pm`$ yields

```math
\frac{d}{dt}\big(e^{2t}V\big)
=\frac{2b_{N-1}^2}{a} e^{2t}|u_{N-1}(t)|^2.
```

In particular $`D`$ starts at zero and increases monotonically at each fixed dimension. Define $`t_y=\tfrac12\log(4N/y)`$. Integration to $`r=t_z`$ gives

```math
D=\frac{4N b_{N-1}^2}{a}
\int_z^{4N}\frac{|u_{N-1}(t_y)|^2}{y^2}\,dy.
```

## 2. A reflected solution with a controlled error

Construct an image wave that cancels $`v_N(t)`$ at the missing site. Write

```math
\begin{aligned}
G(x,t)&=\sqrt{N/x}\,
 v_N\!\left(t+\tfrac12\log(x/N)\right),\\
p_j(t)&=v_j(t)+(-1)^{N-1-j}G(j,t).
\end{aligned}
```

Use this definition on $`0\lt x\le N`$, setting $`G=0`$ at zero or whenever the shifted time is nonpositive. For $`N\ge3`$ this extension has two continuous derivatives. It gives $`p_N=0`$, $`p(0)=u(0)`$ on the retained sites and

```math
G_t=G+2xG_x.
```

We show that the alternating component follows the finite recurrence sufficiently closely even when the incident wave is exponentially small in $`y=4Ne^{-2t}`$. In the estimates below constants may depend on $`a,z_0`$ and are uniform for $`z_0\le y\le4N`$. We write $`A\lesssim B`$ for $`|A|\le cB`$ with such a constant.

**Derivative estimate.** For $`0\le k\le2`$ and $`\ell=0,1`$,

```math
\begin{aligned}
\sup_{0\lt x\le N}x^{-\ell}|\partial_x^k G|
&\lesssim N^{-1/2-k-\ell}\\
&\quad{}\times y^{a/2}(1+y)^k e^{-y/2}.
\end{aligned}
```

Indeed, at positive shifted time $`s`$, put $`Y=4Ne^{-2s}=yN/x`$. Stirling's formula gives $`c_N= N^{a-1}(1+O(N^{-1}))/\Gamma(a)`$. Also $`(\cosh s)^{-a}\le(Y/N)^{a/2}`$. For $`m=0,1,2`$,

```math
(\tanh s)^{N-m}\le e^{-Y/2+2m}.
```

This uses $`\log[(1-q)/(1+q)]\le-2q`$ with $`q=e^{-2s}`$. Each of the first two derivatives of $`\tanh s`$ is $`O(Y/N)`$. Differentiating the product for $`v_N`$ therefore bounds its derivative of order $`k`$ by

```math
c N^{-1/2}Y^{a/2}(1+Y)^k e^{-Y/2}.
```

The chain rule contributes $`x^{-k}`$ and the prefactor $`\sqrt{N/x}`$. All remaining powers of $`N/x`$ are absorbed by $`\exp[-y(N/x-1)/2]`$ because $`y\ge z_0`$.

**Residual estimate.** Let $`A`$ be the real skew-symmetric matrix in the equation for $`u`$. Since $`p_N=0`$, we can use both neighbors even at the last site. After removing the alternating sign, component $`j`$ of the residual $`\dot p-Ap`$ is

```math
G_t(j,t)+b_{j-1}G(j-1,t)-b_jG(j+1,t).
```

For $`j\ge1`$, expansion of the square root gives

```math
\begin{aligned}
b_j-b_{j-1}&=1+O(1/j),\\
b_j+b_{j-1}&=2j+O(1).
\end{aligned}
```

Taylor expansion around $`j`$ cancels the leading terms against $`G_t`$. The remainder is bounded by a constant times

```math
j^{-1}|G(j,t)|+|G_x(j,t)|
 +N\sup_x |G_{xx}(x,t)|.
```

At zero only $`-b_0G(1,t)`$ remains, controlled by the first derivative. Taking the Euclidean norm over the sites now gives

```math
\|\dot p-Ap\|_2
\lesssim N^{-1}y^{a/2}(1+y)^2e^{-y/2}.
```

The propagator of $`A`$ preserves norm. Integrating the residual with $`dt=-dy/(2y)`$ therefore gives

```math
\|u(t)-p(t)\|_2
\lesssim N^{-1} y^{a/2}(1+y)e^{-y/2}.
```

Here $`p`$ in the norm is restricted to the first $`N`$ sites. This estimate controls the last component individually.

## 3. The amplitude doubles at the edge

For $`z_0\le y\le N^{1/3}`$, the exact amplitude gives

```math
\begin{aligned}
v_N(t_y)&=\frac{y^{a/2}e^{-y/2}}{\sqrt{N\Gamma(a)}}\\
&\quad{}\times[1+O((1+y)/N)].
\end{aligned}
```

To see the relative precision, use $`q=y/(4N)`$. The hyperbolic cosine contributes a correction $`(1+q)^{-a}`$, and $`N\log\tanh t_y=-y/2+O(y^3/N^2)`$. The last remainder is $`O(y/N)`$ here.

The ratio $`v_{N-1}/v_N`$ is $`1+O((1+y)/N)`$. The bound on $`G_x`$ gives the same relative estimate for $`G(N-1,t_y)/v_N(t_y)`$. Their signs agree on this site. With the norm error from Section 2,

```math
u_{N-1}(t_y)=2v_N(t_y)
\left[1+O\!\left(\frac{1+y}{\sqrt N}\right)\right].
```

For $`N^{1/3}\lt y\le4N`$ the bounds on $`G`$, the norm error and the direct bound on $`(\tanh t_y)^{N-1}`$ give

```math
|u_{N-1}(t_y)|\lesssim
 N^{-1/2} y^{a/2}(1+y)e^{-y/2}.
```

This part of the integral in Section 1 is exponentially small in $`N^{1/3}`$. It is negligible even relative to the main term for $`z\le C\log N`$. Substitution of the doubled amplitude and $`b_{N-1}^2=N(N-1+a)`$ gives the first line of the theorem, since the remaining integral is that of $`y^{a-2}e^{-y}`$ from $`z`$ to infinity. For fixed $`r`$, the same exponential bound shows $`D\to0`$ as $`N\to\infty`$.

## 4. Where the overlap goes

There are two disjoint contributions to the squared norm difference. One lies outside the retained ladder and one inside. We show that each equals $`Q_a(z)[1+o(1)]`$ uniformly in the theorem's range.

**Outside.** Set $`\lambda=-2N\log\tanh r=z+O(z^3/N^2)`$. Stirling's formula, uniformly for $`j\ge N`$, gives

```math
\begin{aligned}
v_j(r)^2
 &=\frac{z^a}{N\Gamma(a)}
   (j/N)^{a-1}e^{-\lambda j/N}\\
 &\quad{}\times [1+O((1+z)/N)].
\end{aligned}
```

The summand decreases with $`j`$ for both values of $`a`$. The rectangle sum differs from the integral by at most its first term. Including the prefactor, the integral is $`(z/\lambda)^a Q_a(\lambda)`$. It is asymptotic to $`Q_a(z)`$ because $`\lambda-z=o(1)`$ and the logarithmic derivative of $`Q_a`$ is bounded above in magnitude on $`[z_0,\infty)`$. The first term is smaller than the integral by a factor $`O((1+z)/N)`$.

**Inside.** For the image, changing variables to $`y=zN/x`$ gives

```math
\int_0^N G(x,r)^2\,dx
 =N\int_z^{4N}v_N(t_y)^2\,\frac{dy}{y}.
```

The estimates in Section 3 for $`v_N`$ and the exponential bound in Section 2 give $`Q_a(z)[1+o(1)]`$. Replacing the integral by the sum over $`0\le j\lt N`$ costs at most

```math
N\sup_x |\partial_x(G^2)|
\lesssim N^{-1} z^a(1+z)e^{-z}.
```

Since $`Q_a(z)`$ is comparable to $`z^{a-1}e^{-z}`$ for $`z\ge z_0`$, this cost is $`o(Q_a(z))`$. The norm error in Section 2 is $`o(\sqrt{Q_a(z)})`$ as well. Thus the image gives the asserted interior error.

The two states are real and normalized. Hence $`1-\langle v,u\rangle=\|v-u\|_2^2/2`$. The limiting lower bound $`1-Q_a(z_0)\gt0`$ ensures positive overlap for all sufficiently large $`N`$. This proves the fidelity formula.

## 5. How many levels are necessary?

Fix $`\delta\gt0`$. Let $`N_\delta(r)`$ be the least dimension of the abrupt ladder with relative variance error at most $`\delta`$ at time $`r`$. The exact monotonicity in Section 1 makes this a guarantee for every earlier time too. As $`r\to\infty`$,

```math
\begin{aligned}
4e^{-2r}N_\delta(r)
 &=4r+a\log(4r)\\
 &\quad{}-\log[\delta\,\Gamma(a+1)]+o(1).
\end{aligned}
```

In particular $`N_\delta(r)\sim r e^{2r}`$.

For the proof, call the displayed right side without its remainder $`L`$. At $`z=L\pm\eta`$ for fixed $`\eta\gt0`$, rounding $`N`$ to an integer changes $`z`$ by $`o(1)`$. In this range the theorem gives

```math
D\sim \frac{e^{4r}z^a e^{-z}}{\Gamma(a+1)}
\longrightarrow \delta e^{\mp\eta}.
```

This proves the upper bound. For the lower bound we need to exclude **all** smaller dimensions. If $`1\le z\le L-\eta`$, then $`\log N=2r+\log(z/4)`$ ensures the uniform range of the theorem. For $`z\to\infty`$ the same asymptotic equivalent for $`D`$ applies, and $`z^a e^{-z}`$ decreases on $`[1,\infty)`$. Bounded $`z\ge1`$ gives divergence of $`D`$. For $`z\lt1`$ and growing $`N`$, compare with the earlier time at $`z=1`$ using monotonicity. For bounded dimensions the finite difference form for $`V`$ has a strictly positive minimum on the unit sphere, since it vanishes only if every amplitude is zero. Sending $`\eta`$ to zero proves the expansion without assuming monotonicity in dimension.

By contrast, fix $`0\lt f\lt1`$ and let $`z_f`$ solve $`1-Q_a(z_f)=\sqrt f`$. The least abrupt dimension with final fidelity at least $`f`$ is asymptotic to $`z_f e^{2r}/4`$. Indeed the fidelity formula applies uniformly on compact positive intervals of $`z`$. When $`z\to0`$, the retained probability bounds the squared overlap by Cauchy–Schwarz and is $`O(z^a)`$, since $`\sum_{j\lt N} c_j=O(N^a)`$.

The [static taper](taper.md) addresses the cost of reflection by changing the upper couplings while keeping the physical variance fixed as the observable.
