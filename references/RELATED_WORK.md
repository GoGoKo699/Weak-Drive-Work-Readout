# Prior work and attribution

## Individual work with many copies

Perarnau-Llobet, Bäumer, Hovhannisyan, Huber, and Acín formulate compatibility between mean energy change and TPM on diagonal states. Their Appendix B.2 takes the same cyclic weak qubit stroke, fixes an arbitrary finite number of copies, and chooses the rotation sufficiently weak to rule out exact compatibility. Their proof uses the nonzero work labels to fix the mean and also applies when the two zero labels are grouped. The present result quantifies the dependence and supplies a matching-order construction at a fixed known drive. [Physical Review Letters 118, 070601 (2017), Section V and Appendix B.2](https://arxiv.org/pdf/1606.08368)

Wu and colleagues experimentally implement the earlier two-copy receiver. Its weak-drive scheme retains the fraction $`\sqrt{p/(1-p)}`$ of the coherent mean alongside the calibrated diagonal probabilities. The present subcritical bound quantifies how that fraction grows with copy count. [Science Advances 5, eaav4944 (2019), Eq. 8](https://arxiv.org/pdf/1903.02011)

## Two separate energy labels

Wu, Bäumer, Tang, Hovhannisyan, Perarnau-Llobet, Xiang, Li, and Guo require the classical joint distribution for diagonal inputs and the initial marginal for all inputs. They optimize the accuracy of the final marginal on two identical preparations. In the interior $`0\lt p\lt1`$, exact recovery occurs precisely for $`1/3\le p\le2/3`$. [Physical Review Letters 125, 210401 (2020), Eqs. (2)–(6), discussion following Eq. (6) and Appendix B](https://arxiv.org/pdf/2011.09100)

The [two-copy calculation](../science/spin_program.md#two-identical-copies) recovers that interval even when the receiver need only give work values. The [joint receiver](../science/joint_receiver.md) allows the block size to depend on the supplied drive and achieves both marginals exactly at every transition probability. Near either commuting endpoint the required count grows inversely with the smaller transition probability. This order of quantifiers is consistent with the fixed-budget obstruction of Perarnau-Llobet et al.

Micadei, Landi and Lutz recover multi-time path probabilities with a Bayesian-network protocol. Their comparison to work measurements assumes that the eigenbasis of the source state has been determined. The joint receiver here knows the energy projectors and the drive, uses no source eigenbasis, and emits a pair on every trial. [Extracting Bayesian networks from multiple copies of a quantum system, arXiv:2103.14570v2, p. 3](https://arxiv.org/pdf/2103.14570)

## The identity-drive limit

Hovhannisyan and Imparato study positive work distributions under exact energy balance, no work for an untouched Hamiltonian, and fluctuation-theorem compatibility. Their Lemma 2 assumes differentiability in the unitary at the identity for fixed outcome labels. Here the number of inputs depends on the drive. The finite joint construction gives a uniform change probability of order the absolute rotation angle and uses a changing block dimension. The [construction attaining the copy limit](../science/polar_receiver.md#how-frequently-do-the-labels-differ) has a different coherent-input limit. [Quantum 8, 1336 (2024), Section 3.2](https://doi.org/10.22331/q-2024-05-06-1336)

## Spin limits and exact calibration

Guţă and Kahn derive the spin decomposition of qubit product states, the geometric weights within each spin and the large-spin limit to a thermal oscillator. See [Physical Review A 73, 052108 (2006), Sections IV and V](https://arxiv.org/pdf/quant-ph/0512075). Their local asymptotic normality theorem transfers statistical experiments with vanishing approximation error. The [common coefficient](../science/common_limit.md) uses the geometric limit twice. A diagonal test in the work problem produces a weighted tridiagonal matrix. The same weights reappear when averaging over spins inside one energy layer. This permits a positive construction using the finite weighted matrices.

The resulting measurement has exact marginals and exact calibration for every sufficiently small positive drive at each fixed coefficient above the threshold. This uses a [shared subtraction near the poles](../science/polar_receiver.md) and a final layer correction. Approximate transfer of experiments alone leaves those finite equalities and the positivity of both unchanged effects to be established.

## Mathematical ingredients

The construction uses the standard Schur decomposition and angular-momentum ladder coefficients. Bacon, Chuang, and Harrow provide an efficient Schur transform via successive Clebsch–Gordan transforms. The alternating bond split, common diagonal correction and copy analysis are developed here. [Physical Review Letters 97, 170502 (2006)](https://arxiv.org/abs/quant-ph/0407082)

For the measurement, trace-norm and permutation background, see the [educational route](../learning/README.md).
