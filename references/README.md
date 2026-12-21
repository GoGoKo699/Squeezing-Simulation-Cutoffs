# What is known about the cutoff?

[Overview](../README.md) · [Model](../science/model.md) · [Learning guide](../learning/README.md)

## The comparison that matters

Miranowicz, Leoński and Tanaś [2] already define the finite single-mode squeeze operator and give a Fock expansion. Their overlap calculation in Eqs. (11)–(12) addresses convergence to the full squeezed vacuum, with explicit analysis there for small squeezing. At fixed gain a sufficiently large ladder is accurate. Here the gain grows with the ladder size, and the observable to be estimated shrinks at the same time. Even convergence of the entire state in norm does not control this relative error. The [reflection proof](../science/hard-boundary.md) computes both quantities in that joint limit.

Li et al. [3] simulate the even sector on superconducting qubits. Figure 7 of their preprint explicitly distinguishes the full, truncated and hardware Wigner functions and discusses artifacts of the photon cutoff. This motivates separating finite-space dynamics from additional errors of preparation and control. The example in this repository is an ideal numerical experiment. It makes no estimate of the errors on their processor.

Several other questions use the same vocabulary.

- **Optimizing over states.** Figurny, Orłowski and Wódkiewicz [4] study minimum fluctuations for truncated photon operators. A minimum over a sector does not specify what vacuum evolution under a particular generator will attain. Our simple bound on all supported states is used only to certify the order of the cost. We make no claim to the exact minimum variance.
- **Approximating an operator.** Provazník, Filip and Marek [5] discuss numerical errors in continuous-variable simulations, including the distinction between truncating a matrix exponential and exponentiating a truncated matrix. The three procedures in the [model](../science/model.md) retain that distinction. Our remedy uses a modified unitary evolution inside the specified dimension.
- **Changing the power of the interaction.** Ashhab et al. [6] identify strong truncation dependence for higher-order squeezing. Their discussion of the quadratic interaction on pp. 7–8 concerns convergence for short evolution times. The phenomenon here occurs for ordinary quadratic squeezing with well-defined infinite evolution.
- **General occupation bounds.** The sublinear local growth condition in Tong et al. [7] does not cover these pair hopping coefficients, which grow linearly. A bound on state error alone would still leave a shrinking second moment to control.
- **Shape of the couplings.** The two-mode ladder and its nonuniform couplings have an optical array realization [8]. Smoothly weakening a lattice Hamiltonian near a boundary is an established technique [9]. The specific contribution of the [cubic construction](../science/taper.md) is the simultaneous state and physical variance bound throughout the evolution, with matching dimension order. It uses the original readout on the changed state.

The proofs derive the boundary term, reflected wave, stability estimate and lower bounds directly. They use elementary operator identities, Stirling asymptotics, the binomial series and variation of constants. These comparisons identify the scope of the results and do not certify exhaustive priority.

## Bibliography

1. C. Weedbrook et al. [Gaussian Quantum Information](https://arxiv.org/abs/1110.3234v1). Version 1 (2011), Secs. II.A and II.B. Background on oscillator conventions, vacuum noise and squeezing.
2. A. Miranowicz, W. Leoński and R. Tanaś. [Finite-dimensional squeezed vacuum and its generation](https://miran.web.amu.edu.pl/miran_pdf/98nasa2.pdf). NASA conference publication 206855 (1998), pp. 91–96. Finite generator and overlaps.
3. H. Li et al. [Digital Quantum Simulation of Squeezed States via Enhanced Bosonic Encoding and its Demonstration With Superconducting Qubits](https://doi.org/10.1002/andp.202500333). Annalen der Physik 538 (2026), e00333. [Preprint and figure numbering](https://arxiv.org/abs/2505.10895).
4. P. Figurny, A. Orłowski and K. Wódkiewicz. [Squeezed fluctuations of truncated photon operators](https://doi.org/10.1103/PhysRevA.47.5151). Physical Review A 47 (1993), 5151. The comparison above uses the published abstract.
5. J. Provazník, R. Filip and P. Marek. [Taming numerical errors in simulations of continuous variable non-Gaussian state preparation](https://doi.org/10.1038/s41598-022-19506-9). Scientific Reports (2022). [Open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9532453/).
6. S. Ashhab, F. Fischer, D. Lonigro, D. Braak and D. Burgarth. [Finite-dimensional approximations of generalized squeezing](https://arxiv.org/abs/2508.09041). arXiv:2508.09041 (2025).
7. Y. Tong, V. V. Albert, J. R. McClean, J. Preskill and Y. Su. [Provably accurate simulation of gauge theories and bosonic systems](https://arxiv.org/abs/2110.06942). arXiv:2110.06942 (2021), local quantum-number growth assumptions.
8. A. A. Sukhorukov, A. S. Solntsev and J. Sipe. [Classical Simulation of Squeezed Vacuum in Optical Waveguide Arrays](https://arxiv.org/abs/1303.3623). arXiv:1303.3623 (2013).
9. M. Vekić and S. R. White. [Smooth Boundary Conditions for Quantum Lattice Systems](https://arxiv.org/abs/cond-mat/9310053). arXiv:cond-mat/9310053 (1993).
