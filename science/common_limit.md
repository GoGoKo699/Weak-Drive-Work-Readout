# The leading cost of both energy labels

Does distinguishing the two zero-work histories require more copies than reporting their common work value? The four-outcome measurement obeys two additional positivity constraints. A [specific work receiver](spin_program.md#separately-calibrated-energy-marginals) violates one of them. Optimizing the two measurements separately gives **a ratio of copy counts tending to one**.

Use the [known qubit drive and exact statistical requirements](model.md). Write $`n_{\min}`$ for the minimum number of identical preparations for the cyclic work value and $`n_{\mathrm{pair}}`$ for both labels. At a weak drive,

```math
\begin{aligned}
\lim_{p\downarrow0}p\,n_{\min}(p)&=C_*,\\
\lim_{p\downarrow0}p\,n_{\mathrm{pair}}(p)&=C_*,\\
2/\pi\le C_*&\le1 .
\end{aligned}
```

The same pair limit applies near a swap with $`p`$ replaced by $`1-p`$ through [final relabeling](joint_receiver.md#the-two-observables-and-the-copy-bound). We give a variational formula for the common constant. Its closed form and the optimal finite counts remain open. Each completed measurement is exactly calibrated. The limiting argument establishes when such a measurement exists.

## A family of diagonal tests

For $`0\lt z\lt1`$ let $`h=h(z)=(1-z)/(1+z)`$. Write $`P(z)`$ for the diagonal probability matrix with entries $`P_r=(1-h)h^r`$ on levels $`r=0,1,\ldots`$. For $`c\gt0`$ form the real symmetric tridiagonal matrix $`K`$ with entries

```math
K_{rr}=z,\qquad
K_{r,r+1}=-\sqrt{z(r+1)/c}.
```

Define the trace norm

```math
f_c(z)=\|\sqrt{P(z)}\,K\sqrt{P(z)}\|_1 .
```

The weighted matrix is trace class since the absolute entries are summable. On every compact subinterval of $`(0,1)`$ the geometric decay is uniform, so finite principal compressions converge in trace norm uniformly there. This also gives continuity in $`z`$ and in $`c\gt0`$. Our coefficient is

```math
C_*=\inf\{c\ge 2/\pi :
 f_c(z)\le1\ \text{for all }0\lt z\lt1\}.
```

To see why $`c=1`$ suffices in this formula, let $`X`$ have only the two adjacent diagonals with entries $`X_{r,r+1}=X_{r+1,r}=\sqrt{r+1}`$. Put $`H=zI-\sqrt{z(1-z^2)/c}\,X`$. With $`P=P(z)`$, entrywise comparison gives

```math
\sqrt P K\sqrt P=(PH+HP)/2
```

because $`2\sqrt h/(1+h)=\sqrt{1-z^2}`$. By the triangle inequality and the Hilbert–Schmidt product bound applied to $`\sqrt P(\sqrt P H)`$,

```math
\begin{aligned}
f_c(z)&\le\sqrt{\mathrm{Tr}(PH^2)}\\
&=\sqrt{z^2+(1-z^2)/c}.
\end{aligned}
```

Indeed $`\mathrm{Tr}(PX^2)=\sum_r P_r(2r+1)=1/z`$, which also ensures the required square summability. These identities can equivalently be obtained by taking limits of finite matrices.

Continuity makes $`C_*`$ feasible in the formula. For $`c\gt C_*`$ the weighted matrix is a convex combination of its value at $`C_*`$ with weight $`\sqrt{C_*/c}`$ and the diagonal $`zP`$ with the remaining weight. The latter has trace norm $`z\lt1`$. Thus $`f_c(z)\lt1`$ with a positive uniform margin on each compact subinterval. Near zero and one we need separate estimates.

## Necessity for a work value

Symmetrize the receiver. The [mean identity](converse.md#symmetry-pins-the-first-moment) fixes $`M=E_+-E_-`$ to the empirical average of $`D=pZ-\sqrt{p(1-p)}X_{\mathrm{qubit}}`$. Here $`X_{\mathrm{qubit}}`$ denotes the Pauli matrix. On the diagonal product

```math
T=\left[(I+zZ)/2\right]^{\otimes n}
```

the two-point measurement (TPM) requires $`\mathrm{Tr}[T(E_++E_-)]=p`$. Sandwich each positive effect by $`\sqrt T`$ and use the triangle inequality to get

```math
\|\sqrt T(M/p)\sqrt T\|_1\le1 .
```

This is a product-state test from the [relaxed dual](spin_program.md#relaxed-dual-certificate-by-a-mixture-of-energy-layers). The fully mixed test already gives $`\liminf_{p\downarrow0}p\,n_{\min}(p)\ge2/\pi`$. Consider any sequence of feasible blocks with $`p\downarrow0`$ and $`np\to c`$ finite. Hence $`n\to\infty`$ and $`c\ge2/\pi`$.

Within total spin $`j`$, index the magnetic levels by $`r=j-m`$. The diagonal state conditional on this spin has probabilities proportional to $`h^r`$ on $`0\le r\le2j`$, since each step exchanges one ground population for one excited population. The multiplicity register is maximally mixed. The concentration of $`2m/n`$ about $`z`$ follows from binomial sampling. The conditional law of $`r`$ is dominated by the untruncated geometric law, so $`x=2j/n`$ also converges to $`z`$ in probability. This is the [thermal spin limit](../references/RELATED_WORK.md#spin-limits-and-exact-calibration).

The restriction $`K_n=M_j/p`$ has diagonal and upper adjacent entries

```math
\begin{aligned}
(K_n)_{rr}&=x-2r/n,\\
(K_n)_{r,r+1}
&=-\sqrt{\frac{1-p}{np}}\,
 \sqrt{(x-r/n)(r+1)}.
\end{aligned}
```

For fixed $`R`$ compress the weighted matrix to the first $`R`$ levels of each spin, padding short blocks by zeros. Compression cannot increase trace norm. The full norm before compression is the spin-probability average of the conditional norms because different blocks are orthogonal. The compressed norms are uniformly bounded at fixed $`R`$ and converge in probability to the corresponding norm for $`P(z),K`$. Taking expectations gives a bound of one at every $`R`$. Now let $`R\to\infty`$ to get $`f_c(z)\le1`$. The argument works at each fixed positive $`z\lt1`$, proving $`c\ge C_*`$.

## Sufficiency for a pair

Fix $`c\gt C_*`$ and take $`n=2\lceil c/(2p)\rceil`$. We will build four positive effects for all sufficiently small $`p`$. As in the [finite measurement](joint_receiver.md#marginals-within-each-spin), let $`J_z`$ be half the sum of the Pauli $`Z`$ operators. In a spin block define

```math
\begin{aligned}
A&=I/2-J_z/n,\qquad B=A+M_j,\\
\delta_j&=1/2-j/n .
\end{aligned}
```

Use provisional change effects $`E_+=E_{01}`$, $`E_-=E_{10}`$ with difference $`M_j`$ and sum $`F`$. The unchanged effects are $`I-A-E_+`$ and $`A-E_-`$. We need both to dominate $`\delta_j I/2`$ and the [magnetic-layer mean](joint_receiver.md#the-budget-in-an-energy-layer) to satisfy $`\mathbb E_m F\le p`$. Throughout, this mean averages the diagonal at fixed $`m`$ over all compatible spins with their multiplicities.

Use a convex mixture depending **only on the spin** $`x=2j/n`$. Choose a small fixed $`a\gt0`$ as below, with $`2a\lt0.999`$.

| Spin fraction | Provisional choice |
|---|---|
| Through $`a`$ | Spectral parts |
| $`a`$ to $`2a`$ | Linear interpolation to the interior construction |
| $`2a`$ to $`0.999`$ | Interior construction |
| $`0.999`$ to $`0.9995`$ | Linear interpolation to the polar construction |
| Above $`0.9995`$ | Polar construction |

Using a single weight for the entire matrix preserves positivity and the prescribed difference even on superpositions of magnetic levels. Write $`z=2|m|/n`$ for the absolute polarization and $`r=j-|m|`$ for the distance to the nearer end. The [polar construction](polar_receiver.md) treats the nearly fully polarized spins where one unchanged effect can have zero reserve.

### Spectral parts

Take $`E_\pm=(|M_j|\pm M_j)/2`$. Their norms are at most $`\sqrt p`$. For any sequence of magnetic layers with $`z\to z_0`$, the unweighted spectral prescription across all spins gives

```math
\mathbb E_m |M|/p
\longrightarrow \mathbb E|z_0+G/\sqrt c|
```

for a standard normal variable $`G`$. Indeed this layer trace equals the expectation in any one computational word of the layer by symmetry. Measuring the commuting single-copy summands of $`M/p`$ gives a sum of independent variables with total mean $`2m/n`$ and variance $`(1-p)/(np)`$. Each centered term has size at most $`2/(n\sqrt p)`$, which vanishes. Apply the central limit theorem to the centered sum and use the bounded second moment for convergence of the absolute first moment. Reflection handles either sign of $`m`$.

At $`z_0=0`$ the limit is $`\sqrt{2/(\pi c)}\lt1`$. Choose $`a`$ so the limit stays strictly below one for $`0\le z_0\le2a`$.

### Interior construction

On $`a\le x\le0.9995`$ take a fixed integer $`R`$, chosen below. The two ends each have $`R`$ levels and are disjoint for sufficiently large $`n`$. At the positive end use the first $`R`$ levels of $`K_n`$ and $`P(x)`$, denoted by $`L`$ and $`W`$ respectively. Keep their original entries. For a Hermitian matrix $`Y`$ let $`[Y]_\pm=(|Y|\pm Y)/2`$. On this end take

```math
E_\pm/p=W^{-1/2}
 [\sqrt W L\sqrt W]_\pm W^{-1/2}.
```

These positive effects have the prescribed difference. Their weighted diagonal cost is exactly

```math
\mathrm{Tr}(WF)/p=\|\sqrt W L\sqrt W\|_1
```

for this end contribution. Reflect the pair to the other end and exchange outcomes. With $`e_r=|j,j-r\rangle`$ ordered from the positive end, the reflection $`e_r\mapsto(-1)^r e_{2j-r}`$ reverses $`M_j`$.

For each remaining diagonal entry of $`M_j`$ use its positive and negative parts. For every adjacent bond outside the two end matrices, including each crossing bond, take the positive and negative parts of the Hermitian two-level matrix with that bond and zero diagonal. Sum these terms into the respective effects. All entries of the required difference are included exactly once. Each end costs $`O_{c,a,R}(p)`$ in norm because the finite weight matrices have uniformly bounded inverses. The remaining terms cost $`O(\sqrt p)`$ by bounded row sums. Both here and on the spectral support, $`\delta_j`$ is bounded away from zero, so each unchanged effect dominates $`\delta_j I/2`$ eventually.

For a sequence $`z\to z_0\in[a,0.9995]`$ the [layer spin tail](receivers.md#explicit-finite-budget) is

```math
\Pr_m(r\ge l)=
\frac{\binom{n}{k-l}}{\binom{n}{k}}
\le h(z)^l,\qquad k=n/2-|m|.
```

For each fixed $`l`$ the ratio tends to $`h(z_0)^l`$. Thus the geometric weights used to build the end matrices also arise from the layer average. At fixed $`r`$, $`x=z+2r/n\to z_0`$. By continuity the limiting end cost divided by $`p`$ is the first $`R`$ levels' compressed trace norm at $`z_0`$, at most $`f_c(z_0)`$, before applying the mixture weight.

The leftover diagonal cost of $`F/p`$ is bounded by

```math
(1+2\sqrt{(r+1)/c})\,\mathbf 1_{r\ge R-1}
```

because each adjacent bond contributes its absolute magnitude to each incident diagonal and $`np\ge c`$. This includes the crossing bond at $`R-1`$. For $`z\to z_0\ge a`$ we eventually have $`z\ge a/2`$, so $`\Pr_m(r=l)\le h(a/2)^l`$. Choose $`R`$ so that summing this bound against $`h(a/2)^r`$ costs less than half the minimum of $`1-f_c`$ on the compact interval. Such a choice is possible by geometric convergence. Thus the end and leftover costs together have a limiting upper bound strictly below one.

### Combining the layers

Suppose there are violating layers for a sequence $`p\downarrow0`$. Pass to a subsequence with $`z\to z_0`$.

* At $`z_0=1`$, every compatible spin eventually uses only the [polar rule](polar_receiver.md#minority-budget). Its finite inequality covers the extreme layers as well.
* For $`0\lt z_0\lt1`$ the tail of $`r`$ is uniformly geometric. Each mixture weight tends at fixed $`r`$ to its value at $`z_0`$. The spectral diagonal of $`F/p`$ is bounded by the square root of the corresponding diagonal of $`K_n^2`$, hence by $`1+2\sqrt{(r+1)/c}`$. The interior bound adds at most a fixed constant from its finite end matrices. The polar diagonal is at most $`z+2r/c`$ by the minority bound. Thus the weights can be passed through the averages by a summable majorant, including when a weight tends to zero. Each branch whose weight has a positive limit has a limiting upper bound strictly below one before weighting. For the polar branch this follows by summing its minority envelope over the whole layer as in the [polar estimate](polar_receiver.md#minority-budget). The weights sum to one.
* At $`z_0=0`$, the probability of $`x\ge a`$ is exponentially small. Indeed the binomial tail ratio above compares $`\binom{n}{\lfloor n(1-a)/2\rfloor}`$ to $`\binom{n}{k}`$ with $`k/n\to1/2`$. Stirling's formula gives a strictly negative exponential rate. Since the provisional effects sum to identity and $`1/p=O(n)`$, this region contributes vanishing normalized cost. The spectral limit is strictly below one.

Each case contradicts the violation. Hence $`\mathbb E_m F\le p`$ simultaneously in all layers for sufficiently small $`p`$.

### Exact completion and resources

The difference already has layer mean $`2pm/n`$. Both changes therefore have identical shortfall $`C_m=(p-\mathbb E_m F)/2`$, with $`0\le C_m\le pk/n`$. The [reserve estimate](joint_receiver.md#completing-the-joint-measurement) gives $`D_m=\mathbb E_m\delta_j\ge2k/(3n)`$ for even $`n\ge48`$. In each spin form the diagonal matrix with entries $`C_m\delta_j/D_m`$ for $`k\gt0`$ and zero otherwise. Add it to both changes and subtract it from both unchanged effects. Its entries are at most $`3p\delta_j/2\le\delta_j/2`$ eventually. This preserves positivity and both marginals, recovers the entire TPM table and produces one pair in every trial.

The [spin implementation](joint_receiver.md#implementation-and-scope) uses the known drive, classical preprocessing and ideal control with $`O(\log n)`$ coherent qubits. Neither the oscillator matrix nor the symmetric representation adds source copies. This is an asymptotic copy guarantee with no bound on gate synthesis accuracy or the onset value of $`p`$.

Subtracting the labels gives a work receiver. Since every fixed $`c\gt C_*`$ works eventually and the converse already applies to work alone, both limits follow. The [coherent-input example](polar_receiver.md#how-frequently-do-the-labels-differ) explains why the [finite joint receiver](joint_receiver.md) remains useful when rare changes on all states are also required.
