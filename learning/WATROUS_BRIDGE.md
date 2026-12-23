# From Watrous to weak-drive work readout

The experiment begins with a qubit in an unknown state and a known drive. We want one work label that agrees with two-point energy measurements on energy-diagonal inputs, while its mean still includes the energy change due to coherence. We also ask for a pair of labels that preserves the undisturbed initial and final energy statistics separately. John Watrous’s *The Theory of Quantum Information* supplies the operator and measurement language needed to express these requirements.

## The source and reading route

Use John Watrous’s *The Theory of Quantum Information*, published by Cambridge University Press in April 2018. The section numbers refer to the author's publicly accessible pre-publication manuscript. [Author’s book page](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

| Read | Use it here |
|---|---|
| §§1.1.2–1.1.3, linear operators and operator norms | View the energy difference as a Hermitian operator. Its operator norm is its largest absolute eigenvalue, while its trace norm sums all absolute eigenvalues. [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) |
| §2.1.2, quantum states of registers | Express independent preparations as $`\rho^{\otimes n}`$. A permutation changes their order while preserving the product state. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| §§2.3.1–2.3.2, measurements | Use Watrous’s effects $`\mu(a)`$ as $`E_w`$ for the work labels. Read them through positive semidefiniteness, their identity sum and the Born rule. [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| §§7.1.1–7.1.2, tensor permutations and invariant operators | Average a measurement over permutations. An invariant operator can act in several symmetry sectors. [Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) |
| §1.2.3, semidefinite programming | Recognize a feasibility problem with linear constraints on positive matrices. [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) |

## Two probabilities and their difference

Let $`H=|1\rangle\langle 1|`$, use the gap as the energy unit, and let $`p`$ be the energy flip probability under $`U_p=\sqrt{1-p}\,I+i\sqrt p\,Y`$. A standard two-point measurement (TPM) measures energy, applies the drive, and measures energy again. On an energy-diagonal input it yields $`+1`$ with probability $`p\rho_{00}`$ and $`-1`$ with probability $`p\rho_{11}`$. Both no-flip histories give the same work label $`0`$.

For a general input, the change in expected energy of the unitary evolution before inserting any measurement is $`\mathrm{Tr}(D\rho)`$, where $`D=pZ-sX`$ and $`s=\sqrt{p(1-p)}`$. The Pauli $`X`$ term depends on energy coherence. A three-outcome receiver expresses the two nonzero probabilities using $`E_+`$ and $`E_-`$. Their difference controls the mean and their sum controls the probability of any nonzero report. Positivity constrains both objects at once. [Exact model](../science/model.md)

## Worked example: two preparations at half mixing

Consider $`p=1/2`$. Measure $`H`$ on the first preparation. Apply $`U_{1/2}`$ to the second and measure $`H`$ on that preparation. Report the second energy minus the first. Every run consumes two preparations and emits one work value.

For a diagonal input with excited population $`x`$, the first energy equals one with probability $`x`$. The second energy is a fair bit on every such input because half mixing takes either basis state to a vector with equal energy populations. Independence gives $`\Pr(+1)=(1-x)/2`$ and $`\Pr(-1)=x/2`$, exactly the TPM probabilities.

Compare the mixed input $`I/2`$ with the coherent input $`|+\rangle=(|0\rangle+|1\rangle)/\sqrt{2}`$. They have identical energy populations. The drive sends $`|+\rangle`$ to $`|0\rangle`$, giving the coherent row below.

| Input | Work −1 | Work 0 | Work +1 | Mean work |
|---|---:|---:|---:|---:|
| Fully mixed | 1/4 | 1/2 | 1/4 | 0 |
| Coherent plus state | 1/2 | 1/2 | 0 | −1/2 |

The energy on the first copy has the same mean in both rows. The second energy responds to the coherent input because the initial energy measurement happened on a different preparation. For any flip probability, this product procedure yields the correct mean by linearity of expectation. Its diagonal-input work law agrees with TPM at half mixing because the final energy is uniform for either initial energy eigenstate. At general flip probabilities, diagonal mixtures retain a correlation between the two TPM energies, whereas measurements on independent preparations yield independent energies. The weak-drive task also requires matching the TPM work law on those mixtures.

## From permutation symmetry to a copy bound

Watrous’s tensor-permutation action preserves $`\rho^{\otimes n}`$, so the receiver can be averaged over this action. Use the Bloch coordinates of $`\rho`$ to expand the expected mean. Pauli strings of a given count of $`X,Y,Z`$ and identities belong to one permutation orbit, and each orbit corresponds to a distinct monomial. Equality on the open Bloch ball fixes the coefficient of every monomial. The averaged mean operator is therefore $`M=n^{-1}\sum_i D_i`$. This coefficient argument connects identical product inputs to an operator identity.

At the maximally mixed input, exact TPM fixes the normalized trace of $`E_++E_-`$ to $`p`$. The triangle inequality for the trace norm of $`M=E_+-E_-`$ bounds that trace from below. The spectrum of $`M`$ is the average of independent fair signs times $`\sqrt p`$. The mean absolute value of the average is of order $`1/\sqrt n`$. Thus a probability budget of order $`p`$ must cover a trace norm of order $`\sqrt{p/n}`$. [Full converse and finite bound](../science/converse.md)

## From positive matrices to a receiver

One construction forms positive effects from squared collective operators. Design the squares so their diagonal entries match TPM and their difference gives $`M`$. The sum still has to fit below identity so that the remaining effect represents work zero. The second construction organizes the task in spin sectors and places rank-one effects on pairs of neighboring spin levels. Each pair contributes the required off-diagonal entry. The diagonal additions match TPM after averaging over total spin at each fixed energy. This receiver retains inverse-flip-probability copy scaling and makes the probability of a nonzero report vanish as the drive weakens. [Receiver constructions](../science/receivers.md)

For a two-copy illustration of the sector average, the one-excitation space is spanned by $`|01\rangle`$ and $`|10\rangle`$. Its two spin vectors are their normalized symmetric and antisymmetric combinations. An operator diagonal in these spin vectors has the same computational-basis diagonal entry on both basis states, equal to the average of the two spin-basis diagonal values. The calibration budget therefore constrains the average at the given energy count. [Spin-block program](../science/spin_program.md)

## Keeping both energies

At $`p=1/4`$, try measuring the two energies on independent copies of the fully mixed state. Both readings are fair. Each pair has probability $`1/4`$. The TPM target has the same marginals, yet it assigns $`3/8`$ to each unchanged pair and $`1/8`$ to each change. Getting the marginals right leaves a correlation to determine.

In the notation of subsection 2.3.1, use a measurement $`\mu(i,b)`$ with a two-bit outcome. Sum its row with $`i=1`$ to get the initial excited effect, and its column with $`b=1`$ to get the final excited effect. If a preliminary measurement has too few changes, the following transfer preserves every row sum and column sum.

| Initial label | Final 0 | Final 1 |
|---|---:|---:|
| 0 | Subtract F | Add F |
| 1 | Add F | Subtract F |

For probabilities, both unchanged entries must cover the subtraction. For effects, both unchanged matrices must dominate the same positive matrix $`F`$ on **every vector**. This is where an operator inequality is stronger than a check of the diagonals.

The [joint receiver](../science/joint_receiver.md) achieves that margin by treating different total spins separately. A high spin acts like a symmetric group of qubits. Measure one energy fraction on each half, then compare both fractions with one uniformly random threshold. If the fractions are $`1/4`$ and $`3/4`$, the threshold lies between them half the time. The resulting pair is 11 with probability $`1/4`$, 01 with probability $`1/2`$ and 00 with probability $`1/4`$. This is one conditional step of the construction. After averaging within an energy layer, the receiver adds the necessary changes by the transfer above.

## A layer with one excitation

Take $`p=1/4`$ and $`n=96`$. The layer containing one excitation has magnetization 47. One spin-48 vector and 95 spin-47 vectors make up this layer. The target probability for 10 is $`p/96=1/384`$.

At spin 47 all 94 qubits of the symmetric representation start in zero. The initial half cannot produce a one, so the provisional 10 probability is zero. At spin 48 the initial half contains the excitation with probability $`1/2`$. In that event its fraction is $`1/48`$, while the second half starts in all zeros. For 10 the final half must record no ones, with probability $`(3/4)^{48}`$, and the threshold must fall below $`1/48`$. The provisional 10 probability at spin 48 is therefore $`(3/4)^{48}/96`$.

Averaging over all 96 vectors gives a 10 probability of $`(3/4)^{48}/96^2`$. Let $`C`$ be the shortfall from $`1/384`$. Spin 48 has no reserved weight. Each spin-47 vector gets a transfer of $`96C/95`$, less than its available $`1/96`$. This raises the layer probability by exactly $`C`$. Both marginals remain fixed, so the complete layer table in order 00, 01, 10, 11 becomes $`(285,95,1,3)/384`$.

The [operator proof](../science/joint_receiver.md#completing-the-joint-measurement) controls these transfers in all layers simultaneously. The [finite checks](../verification/README.md) include all 49 spin blocks for this example.

## The price of keeping the two zero histories

A pair separates 00 from 11. Its two unchanged effects must remain positive, even when no such split was needed for a work value alone. To see why the extra requirement has no leading copy cost, connect three ideas from Watrous.

1. **Trace norm.** For a diagonal product state $`T`$, multiply the two positive change effects on both sides by $`\sqrt T`$. The sum of their traces is the probability of a change, fixed to $`p`$. Their difference has trace norm at most that sum. Every diagonal population gives a test of this kind.
2. **Permutations.** In a spin block the level $`r`$ steps below the top has probability proportional to $`h^r`$, with $`h`$ the excited-to-ground population ratio. For example, ground probability $`3/4`$ gives successive weights in the ratio $`1/3`$. The same geometric weights appear in the limit when averaging over spins at a fixed energy fraction. One calculation therefore guides both the lower bound and the receiver.
3. **Positive parts.** On a finite group of levels with weight matrix $`W`$, take the positive and negative parts of the weighted mean matrix. Undo the weighting by multiplying both sides by $`W^{-1/2}`$. This preserves positivity and restores the required difference. The weighted cost of the two parts equals the trace norm used in the lower bound. The [interior construction](../science/common_limit.md#interior-construction) also handles the bonds at the ends of the group.

Near a pole the cost of rare outcomes needs finer control. Consider the [polar rule](../science/polar_receiver.md) at $`n=100`$, $`p=0.0064`$, using the one-excitation layer alone. At top spin the initial measured site holds the excitation with probability $`1/100`$. Conditional on that event, the other site starts in zero, so the probability of final zero is $`1-p`$. Only one of the 100 layer vectors is at top spin. Before subtraction the layer average for 10 is $`(1-p)/100^2`$.

| One-excitation event 10 | Layer probability |
|---|---:|
| Reading two sites directly | 0.00009936 |
| Required by TPM | 0.00006400 |
| After removing the shared positive part | 0.00006186 |

The subtraction reduces each change probability by $`(3/8)/100^2`$ and increases both unchanged probabilities by the same amount. This reverses the direction of the transfer in the earlier example. There is now room to fill the small shortfall by the original transfer. This calculation tests a single layer. The [all-layer proof](../science/common_limit.md#combining-the-layers) requires a coefficient strictly above $`C_*`$ and a sufficiently small drive.

Finally compare the two designs on a fully coherent input. The common threshold in the finite construction makes the chance of a change vanish uniformly. The [polar rule on a plus state](../science/polar_receiver.md#how-frequently-do-the-labels-differ) gives limiting probability one half. The shared copy coefficient refers to the stated calibration and marginal requirements.

The source supplies POVMs, norms and the theory of permutation-invariant operators. The thermodynamic calibration conditions, copy law, receiver normalizations and weak-drive estimates are proved in the project’s scientific account.
