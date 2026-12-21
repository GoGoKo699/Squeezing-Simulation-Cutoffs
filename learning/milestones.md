# Thirty milestones in finite squeezing

[Source and notation](README.md) · [Scientific route](../science/README.md) · [Finite checks](../verification/README.md)

The first **11 milestones** build a common physical test from two oscillator models. The next **19** follow two arguments. The first explains what goes wrong at an abrupt boundary. The second changes the couplings and proves what any finite ladder can achieve. The extra space in this phase reflects the need to control both the state and its measured noise.

Roman section numbers refer to [Weedbrook et al., *Gaussian Quantum Information*, v1](https://arxiv.org/pdf/1110.3234v1). The review supplies the physical starting point. The numbered sections of [Hard boundary](../science/hard-boundary.md) and [Taper](../science/taper.md) give the project proofs.

## Background and preliminaries

### M01 · What does a number state count?

Start with the vacuum. Apply the raising operator twice and track the square roots in the two matrix elements. Those factors determine how strongly neighboring pair levels couple.

**Read** II.A, Eqs. (3)–(4) · [Model](../science/model.md).

### M02 · What is one unit of noise?

Use M01 to evaluate the vacuum variance of each quadrature. Both equal one in these units. This fixes the reference against which a claim of squeezing can be tested.

**Read** II.A and II.B.1 · [Model](../science/model.md).

### M03 · Which axis gets quieter?

Starting from M02, follow the change in a quadrature and then square its scale factor to find the change in variance. Reversing the generator exchanges the quiet and noisy axes. The one-mode calculation here tracks momentum.

**Read** II.B.3, Eqs. (31)–(33) · [Phase convention](README.md).

### M04 · Why do even photon numbers suffice in one mode?

Combine M01 and M03. Creating two photons preserves parity, so the vacuum reaches only even occupations. The highest of N retained states has 2N − 2 photons. This identifies the dimension being charged.

**Read** II.B.3 · [Model](../science/model.md).

### M05 · Why does the two-mode problem also have one index?

Use M01 and M02. Creating one photon in each mode preserves their number difference. On the equal-occupation states, the normalized position difference has unit vacuum variance at the start. This supplies a second measurement with the same target noise.

**Read** II.B.7, Eqs. (41)–(43) · [Model](../science/model.md).

### M06 · Where do the two ladder weights come from?

Apply M04 and M05 to a transition from pair index j to j + 1. The one-mode generator includes a factor of one half and the two-mode generator creates one excitation per mode. Derive the common weight √((j + 1)(j + a)) and identify a as ½ or 1, respectively.

**Read** II.A, II.B.3 and II.B.7 · [Model](../science/model.md).

### M07 · What does the ideal state look like far up the ladder?

From M06, check the ratio of consecutive ideal amplitudes and the normalization by the binomial series. At large squeezing the ratio approaches one in the tail. This explains why a fixed number cutoff eventually loses appreciable probability.

**Read** II.B.3 and II.B.7 · [Hard boundary, §1](../science/hard-boundary.md).

### M08 · Where is squeezing hidden in neighboring amplitudes?

Combine M02, M06 and M07. Acting with the measured quadrature brings two adjacent pair levels to a common output. Their weighted amplitudes nearly cancel. Derive the sum of squared differences and recover the ideal variance.

**Read** II.A and II.B.7 · [Model](../science/model.md).

### M09 · What survives when the state ends at the last level?

Use M08 with the next amplitude set to zero. The last difference still contributes. In one mode the quadrature carries an even state into the odd sector, so squaring its restriction to the even sector would erase the signal entirely.

**Read** II.A · [Worked boundary example](README.md) · [Hard boundary, §1](../science/hard-boundary.md).

### M10 · How much can an overlap certify?

Use M07–M09 to compare two tests. Squared overlap measures alignment of normalized states. Relative variance error tests weighted differences against a target that shrinks with squeezing. Identify why a small state error alone gives no uniform guarantee for the second test.

**Read** II.B.3 and II.B.7 · [Model](../science/model.md).

### M11 · What constitutes a fair comparison of simulations?

Bring M04–M10 together. Fix the vacuum, final squeezing, physical axis and N levels. Contrast projecting and renormalizing the ideal answer with evolving a closed ladder. Keep the target and both tests identical when changing the dynamics. These choices define the cutoff problem.

**Read** II.B.1, II.B.3 and II.B.7 · [Scientific route](../science/README.md).

## Narrative and innovation

### M12 · What algebraic change does the abrupt cutoff make?

Use M06 and M11 to multiply the raising and lowering matrices in both orders. The absent upward transition leaves a single projector in their commutator. This local term gives a direct route to the physical noise.

**Read** [Hard boundary, §1](../science/hard-boundary.md).

### M13 · Why does a visit to the last site matter later?

Combine M08 and M12. Differentiate the ratio of actual to ideal variance. Its derivative is a positive weight times the last-site population. The whole history now matters, even when that population is small at the endpoint.

**Read** [Hard boundary, §1](../science/hard-boundary.md).

### M14 · Which scale puts the ideal tail near the boundary?

Use M07 and M13 to extract the factor z = 4N exp(−2r) from the large-r decay of the ideal probabilities. Holding z fixed lets the drive grow with the ladder. Holding r fixed would miss the transition.

**Read** [Hard boundary, §§1 and 3](../science/hard-boundary.md).

### M15 · How can a wave cancel at the first missing site?

From M12–M14, construct the reflected profile by shifting the time in the ideal edge amplitude. The sign alternates by site. Check cancellation at index N and addition at index N − 1. This gives a candidate solution for the finite dynamics.

**Read** [Hard boundary, §2](../science/hard-boundary.md).

### M16 · How accurate must that reflected profile be?

Use M15 to substitute the candidate into the evolution equation. The transport terms cancel. Track the remaining error through norm-preserving evolution and compare it with the small edge amplitude. An absolute error that merely tends to zero could still swamp that amplitude.

**Read** [Hard boundary, §§2–3](../science/hard-boundary.md).

### M17 · Why does the factor of two at the edge become a factor of four?

Insert M16 into M13. The incident and reflected amplitudes are asymptotically equal at the last site in the relevant window. Squaring their sum and integrating the population fixes the coefficient of the incomplete gamma function.

**Read** [Hard boundary, §3](../science/hard-boundary.md).

### M18 · What is the cost of reflection in state norm?

Use M07, M11 and M16 to split the squared error into the omitted tail and the reflected wave inside the ladder. Each contributes the same leading mass. Convert the total into an overlap deficit before squaring to obtain fidelity.

**Read** [Hard boundary, §4](../science/hard-boundary.md).

### M19 · Can the state converge while the measured noise diverges?

Combine M14, M17 and M18 at z = (ln N)/2. Show that fidelity tends to one and the ideal noise vanishes while the simulated variance itself grows without bound. This example distinguishes absolute failure from a large percentage error on a tiny target.

**Read** [Hard boundary, Result and §4](../science/hard-boundary.md).

### M20 · Where does a fixed relative error first become visible?

Use M17 and M18 to balance the squared dimension against the gamma tail. The leading term in z is twice the logarithm of N. The power multiplying the exponential determines the smaller log-log correction and its dependence on the ladder.

**Read** [Hard boundary, Result and §3](../science/hard-boundary.md).

### M21 · How many levels does the abrupt evolution need?

Use M13 and M20 to bracket the smallest acceptable dimension. Monotonicity in time at each dimension helps exclude smaller ladders. Compare the resulting factor of r with the dimension required by M18 for fixed fidelity alone.

**Read** [Hard boundary, §5](../science/hard-boundary.md).

### M22 · Which couplings can change without changing the measurement?

Return to M09 and M11 with the diagnosis in M21. Keep the lower links intact, reduce the upper links by a fixed cubic profile, and use the original quadrature. The state now evolves under a different finite generator at the same dimension.

**Read** [Taper, Construction and guarantee](../science/taper.md).

### M23 · How can one estimate control both diagnostics?

Combine M08, M10 and M22. Divide amplitudes by the square root of their binomial weight. The physical noise becomes a weighted norm squared of first differences. Scaling the norm by the square root of N makes it sensitive to the target noise scale.

**Read** [Taper, §1](../science/taper.md).

### M24 · Why do smooth joins matter?

Apply M22 and M23 to the equation for adjacent differences. The first and second differences of the cubic profile stay small even at the joins. Check how this bounds the terms left after the large neighboring contributions cancel.

**Read** [Taper, §2](../science/taper.md).

### M25 · How much error does the modified generator inject?

Use M07 and M24 to apply the change of generator to the ideal state. Its effect is confined to high pair indices. Factoring the geometric amplitudes before taking differences controls both norms even at the start of the evolution.

**Read** [Taper, §3](../science/taper.md).

### M26 · Why does the estimate hold at every earlier time?

Combine M14, M24 and M25. Integrate the error injected at each earlier time with the stability factor for the remaining evolution. The ideal tail shrinks fast enough toward earlier times to control the entire integral.

**Read** [Taper, §4](../science/taper.md).

### M27 · How does the bound become a physical guarantee?

Use M23 and M26. First bound the relative error in root mean square noise, then convert it to a variance error. Also bound infidelity. Compare with M21 to identify the factor saved by changing the boundary.

**Read** [Taper, §§1 and 4](../science/taper.md) · [Finite checks](../verification/README.md).

### M28 · Could a different preparation use far fewer levels?

Use M09 and M23 to telescope each rescaled amplitude from the first missing site. Weighted Cauchy–Schwarz and normalization give V ≥ 1/N for every state on the ladder. This limits any preparation at fixed relative variance error.

**Read** [Taper, §5](../science/taper.md).

### M29 · What extra cost comes from demanding higher precision?

Combine M07, M27 and M28. The omitted probability bounds infidelity from below. Its exponential decay forces a logarithm of inverse tolerance for the joint test. Match this lower bound with the tapered estimate, keeping the variance-only statement separate.

**Read** [Taper, §§4–5](../science/taper.md).

### M30 · Which resource has been optimized?

Join M11, M19, M21 and M27–M29. Explain why the same physical observable gives different costs for abrupt and tapered dynamics, and why the latter has optimal order in the prescribed ladder. Separate this conclusion from the costs of compiling shaped couplings, measuring the variance and controlling hardware errors.

**Read** [Scientific synthesis](../science/README.md) · [Scope of the checks](../verification/README.md) · [Related work](../references/README.md).
