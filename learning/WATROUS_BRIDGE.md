# From Watrous to weak-drive work readout

The experiment begins with a qubit in an unknown state and a known drive. We want one work label that agrees with two-point energy measurements on energy-diagonal inputs, while its mean still includes the energy change due to coherence. John Watrous’s *The Theory of Quantum Information* supplies the operator and measurement language needed to express those requirements precisely.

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

For a diagonal input with excited population $`q`$, the first energy equals one with probability $`q`$. The second energy is a fair bit on every such input because half mixing takes either basis state to a vector with equal energy populations. Independence gives $`\Pr(+1)=(1-q)/2`$ and $`\Pr(-1)=q/2`$, exactly the TPM probabilities.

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

The source supplies POVMs, norms and the theory of permutation-invariant operators. The thermodynamic calibration conditions, copy law, receiver normalizations and weak-drive estimates are proved in the project’s scientific account.
