# Exact initial and final energy records

One work value hides two different events. A qubit that stays in the ground state and one that stays excited both give zero work in a cyclic drive. Can a positive measurement distinguish the two labels while preserving the energy statistics one would see without an intervening measurement?

**Yes, for every known qubit drive.** Let $`p`$ be its transition probability between the two energy labels and put $`q=\min(p,1-p)`$. For $`q\gt0`$, any even $`n\ge 24/q`$ identical preparations suffice. As $`q\downarrow0`$ the optimal copy count is $`\Theta(1/q)`$. At $`q=0`$ one copy suffices. The apparatus consumes all supplied copies and returns one pair of classical labels. Its guarantee concerns probabilities. It gives no guarantee on a surviving quantum state.

The key is to construct the four effects together. In each spin sector we first get both marginals right and keep the probability of a change small. Then we transfer probability from the two unchanged outcomes to the two changes in equal amounts. This corrects the joint table without changing a marginal. We must prove that both unchanged effects can afford the transfer, including on superpositions of different energy counts.

## The two observables and the copy bound

Let $`P_0,P_1`$ be the rank-one initial energy projectors and $`T_0,T_1`$ the final energy projectors pulled back through the known unitary. Their labels describe the two energies, which can have different initial and final gaps. The source gives independent copies of an unknown qubit state $`\rho`$. A single state-independent POVM returns $`(i,b)`$ with probabilities $`P(i,b)`$. We require

```math
\begin{aligned}
\sum_b P(i,b)&=\mathrm{Tr}(P_i\rho),\\
\sum_i P(i,b)&=\mathrm{Tr}(T_b\rho).
\end{aligned}
```

These two equations hold for every state, including coherent states. On every initial energy-diagonal state we also require the full two-point measurement (TPM) table

```math
P(i,b)=\rho_{ii}\,\mathrm{Tr}(P_i T_b).
```

Here $`p=\mathrm{Tr}(P_0 T_1)=\mathrm{Tr}(P_1 T_0)`$. If $`p\gt1/2`$, exchange the final labels for the construction and undo that exchange on output. In the following proof $`T_b`$ and the word *change* refer to the aligned labels. Thus $`q`$ is the probability of a change on either initial basis state. At $`q=0`$ the aligned projectors coincide and measuring the initial energy gives both labels. For positive $`q`$, choose phases of the initial basis vectors to make the off-diagonal of $`T_1`$ negative real. Since its diagonal is $`(q,1-q)`$ and its determinant vanishes,

```math
T_1-P_1=qZ-sX,\qquad s=\sqrt{q(1-q)}.
```

For the lower bound, subtract the two aligned bits. The result obeys the [three-outcome model](model.md) at flip probability $`q`$, even if the physical energy gaps differ. The [copy converse](converse.md) gives

```math
\liminf_{q\downarrow0} q\,n_{\mathrm{pair}}(q)
\ge \frac{2}{\pi}.
```

Here $`n_{\mathrm{pair}}`$ is the least number of copies for the four-outcome task. The [common limit theorem](common_limit.md) identifies its leading coefficient with the optimum for work alone, at most one. The construction below gives an explicit finite budget and also controls change frequency uniformly. The [three-label mixture](hybrid_receiver.md) guarantees rare changes for work alone. The [negative minor for the alternating receiver](spin_program.md#separately-calibrated-energy-marginals) shows why splitting a zero outcome requires care.

## Marginals within each spin

Write $`J_\alpha`$ for half the sum of Pauli matrices along axis $`\alpha`$. In a spin-$`j`$ sector the required one-bit effects are the restrictions of the empirical averages of $`P_1`$ and $`T_1`$,

```math
\begin{aligned}
A &= I/2-J_z/n,\qquad B=A+M,\\
M &= 2(qJ_z-sJ_x)/n.
\end{aligned}
```

Their expectations on the full product input are the required single-copy probabilities. We use the same effects in every multiplicity space. Set $`\delta_j=1/2-j/n`$. Denote the provisional effects by $`E_{ib}`$, with $`E_+=E_{01}`$ and $`E_-=E_{10}`$. We will have

```math
\begin{aligned}
E_+-E_- &= M,\\
E_{11}&=A-E_-,\\
E_{00}&=I-A-E_+.
\end{aligned}
```

**Low spins, $`j\lt n/16`$.** Take the positive and negative parts $`E_\pm=(|M|\pm M)/2`$. The spin component along any unit axis has norm $`j`$. Thus $`\|M\|=2j\sqrt q/n\le\sqrt q/8`$. Since $`\delta_j\ge7/16`$ and $`q\le1/2`$, this is at most $`\delta_j/4`$. Both $`A`$ and $`I-A`$ dominate $`\delta_j I`$. Consequently each unchanged effect dominates $`3\delta_j I/4`$.

**High spins, $`j\ge n/16`$.** Represent the spin as the symmetric subspace of $`2j`$ qubits. The magnetic basis vector $`|j,m\rangle`$ corresponds to the normalized uniform superposition of strings of weight $`j-m`$. This is an isometry on the input spin, so it uses no extra source copies.

1. With probability $`2j/n`$, measure $`P_1`$ on the first half and $`T_1`$ on the second half. Let $`x,y`$ be the fractions of ones in those two groups of $`j`$ qubits.
2. In that branch draw one uniform threshold on $`[0,1]`$. Return a one for each fraction exceeding the threshold. The conditional one-bit probabilities are $`x,y`$ and the conditional probability of a change is $`|x-y|`$.
3. Allocate the remaining probability equally to 00 and 11, with weight $`\delta_j`$ each.

On the symmetric subspace, the compression of a half-sample average equals that of the full average, by permutation symmetry. In particular the initial one-bit effect is

```math
\delta_j I+\frac{2j}{n}
 \left(\frac I2-\frac{J_z}{2j}\right)=A.
```

The same argument in the final basis gives $`B`$. Both unchanged effects dominate $`\delta_j I`$. Moreover, on $`|j,m\rangle`$ a 10 outcome comes only from the first branch with initial bit one, so

```math
\langle j,m|E_-|j,m\rangle\le (j-m)/n .
```

The analogous 01 bound is $`(j+m)/n`$. These arguments specify provisional positive matrices. The final receiver implements the corrected matrices below.

## The budget in an energy layer

Let $`\mathbb E_m`$ denote the normalized trace over the layer of magnetization $`m`$. On block diagonals this averages the $`|j,m\rangle`$ entries with the [spin multiplicities](receivers.md#explicit-finite-budget). A diagonal product input weights all computational words of a given energy equally. Matching this trace in every layer therefore suffices for TPM calibration.

First take $`m\ge0`$, $`k=n/2-m`$ excitations and $`z=2m/n`$. The target probabilities for 10 and 01 in this layer are $`qk/n`$ and $`q(1-k/n)`$. Their difference in the order 01 minus 10 is already correct because $`\mathbb E_m M=qz`$. We show that the provisional 10 probability does not exceed its target.

For high spins, let $`r=j-m`$. The identity

```math
\mathbb E_m[r(j+m+1)]=k
```

follows by tracing $`J_-J_+`$ on the layer. In a computational word, $`J_+`$ can turn each of its $`k`$ ones into a zero and all such strings are orthogonal. By the high-spin 10 bound and $`j+m+1\ge n/16`$, the high-spin contribution to the layer mean is at most $`16k/n^2`$.

For low spins, extend the positive operator $`(|M|-M)/2`$ to **all** spins for an upper bound on their contribution. Cauchy–Schwarz gives

```math
\begin{aligned}
\mathbb E_m \frac{|M|-M}{2}
&\le \frac{\sqrt{q^2z^2+s^2/n}-qz}{2}\\
&\le \frac{q}{2\sqrt{nq}} .
\end{aligned}
```

Indeed the trace of $`M^2`$ in the layer has diagonal term $`q^2z^2`$ and a sum of $`n`$ squared one-bit flip amplitudes $`s^2/n^2`$. A low spin can occur only if $`k/n\ge7/16`$. Combining the estimates, including layers without low spins, yields

```math
\mathbb E_m E_-\le
\frac{qk}{n}\left(\frac{16}{nq}+\frac{8}{7\sqrt{nq}}\right)
\le \frac{qk}{n}.
```

The last step uses $`nq\ge24`$. For $`m\lt0`$ the same proof bounds 01 with $`k=n/2-|m|`$ and $`r=j-|m|`$. Use $`J_+J_-`$ and the positive part of $`M`$ instead. In either case let $`C_m`$ be the target minus the provisional mean for the less frequent change. This is the shortfall of **both** change probabilities, with $`0\le C_m\le qk/n`$.

## Completing the joint measurement

Define $`D_m=\mathbb E_m\delta_j=(k-\mathbb E_m r)/n`$, where $`k=n/2-|m|`$. For $`|m|\ge1`$ the ladder identity gives $`\mathbb E_m r\le k/(2|m|+1)\le k/3`$. At $`m=0`$ it gives $`\mathbb E_0 j\le\sqrt{n/2}\le k/3`$ because $`n\ge48`$. These cases cover every layer since $`n`$ is even. Therefore $`D_m\ge2k/(3n)`$.

In each spin block form a diagonal operator $`F_j`$ with entries

```math
f_{jm}=
\begin{cases}
C_m\delta_j/D_m & k\gt0,\\
0 & k=0.
\end{cases}
```

At the two extreme layers $`k=0`$ the shortfall is zero. Everywhere,

```math
0\le f_{jm}\le \tfrac32 q\delta_j
\le \tfrac34\delta_j .
```

Add $`F_j`$ to each change effect and subtract it from each unchanged effect. The two subtractions preserve positivity as **operator inequalities** because each unchanged effect already dominates $`3\delta_j I/4`$. The additions are positive. Each row and column sum stays fixed, hence so does normalization. The layer mean of the addition is $`C_m`$. All four TPM entries now agree exactly and the marginals hold on every input.

## How often do the aligned labels differ?

Before correction, the low-spin change effect is $`|M|`$. In a high spin let $`A_1,A_2`$ denote the two initial energy fractions as operators on the two halves and $`B_2`$ the final fraction on the second half. The measured pair $`A_1,B_2`$ commutes. For any unit vector $`\psi`$ in the symmetric subspace the mean absolute difference of their readings is bounded by

```math
\begin{aligned}
\|(A_1-B_2)\psi\|
&\le \|(A_1-A_2)\psi\| + \|A_2-B_2\|\\
&\le (2j-1)^{-1/2}+\sqrt q .
\end{aligned}
```

For the first term, condition the initial-basis statistics on the total fraction $`u`$ of ones. Symmetry makes the first half a sample without replacement. The mean squared difference of the two fractions is $`4u(1-u)/(2j-1)`$. The second term uses the single-site norm of $`T_1-P_1`$. This comparison of norms needs no simultaneous measurement of $`A_2`$ and $`B_2`$.

The correction costs at most $`2\|F_j\|\le3q/2`$ in change probability. Since high spins satisfy $`2j\ge n/8`$, the total probability of a change is uniformly $`O(\sqrt q)`$. A product of top eigenstates of $`T_1-P_1`$ forces at least $`\sqrt q`$ by the mean. Near $`p=1`$ this rare event is **agreement of the original labels** because the final label was exchanged.

## Implementation and scope

A sequential Schur transform can retain the active spin state and a classical spin label as in the [bond receiver](receivers.md#implementing-the-spin-receiver). For a known drive the layer averages and final matrices can be computed before the measurement. Write $`G_{ib}`$ for the four corrected effects in the observed spin block. The isometry

```math
v\longmapsto\sum_{i,b}|i,b\rangle\otimes\sqrt{G_{ib}}\,v
```

followed by measurement of the two output bits implements the POVM. The spin dimension is at most $`n+1`$. This route uses $`O(\log n)`$ coherent qubits under ideal control. The symmetric halves specify the matrices and need never be stored explicitly. Finite-precision gate synthesis and classical preprocessing costs are outside the copy bound.

The [finite checks](../verification/README.md) construct every spin block for selected drives and test the corrected effects. The proof concerns the pair of energies of one system inferred from independent preparations. It makes no assertion about the total work of the block or a measurement that leaves an individual input undisturbed.
