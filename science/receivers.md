# Positive collective receivers

Set $`Q=\sum_i |0\rangle\langle0|_i`$ and $`L=\sum_i|1\rangle\langle0|_i`$. The required mean after symmetrization is $`M=[p(2Q-nI)-s(L+L^\dagger)]/n`$.

## Quadratic receiver

Let $a,b$ be nonnegative with $`a^2+nb^2=p/n`$. Define

```math
\begin{aligned}
A_+&=aL-bQ, & A_-&=aL^\dagger+b(nI-Q),\\
E_\pm&=A_\pm^\dagger A_\pm+b^2Q(nI-Q), &E_0&=I-E_+-E_- .
\end{aligned}
```

On any computational word with $Q=q$, the diagonals of $`L^\dagger L`$ and $`LL^\dagger`$ are $q$ and $`n-q`$. Terms linear in $L$ have zero diagonal. The resulting effect diagonals are $`pq/n`$ and $`p(n-q)/n`$. The identities $`[L^\dagger,L]=2Q-nI`$ and $`QL+L(nI-Q)=(n-1)L`$ give the exact score with $`c=ab(n-1)n`$ in place of $s$.

Controlling the leftover effect uses $`\|L\|\leq(n+1)/2`$, verified from the spin ladder below. Consequently

```math
\|E_++E_-\|\leq 2(a(n+1)/2+bn)^2+b^2n^2/2 .
```

For $`np\leq1`$, $`p\leq1/128`$ and $`n\geq2`$, choose $`a^2=p/(2n)`$ and $`b^2=p/(2n^2)`$. The norm bound is strictly below one because $`a(n+1)/2\leq 3/(4\sqrt2)`$ and $`bn\leq 1/16`$. The retained coefficient is $`p(n-1)/(2\sqrt n)`$. It recovers at least $`\sqrt{np}/4`$ of the coherent score. For $`np\gt 1`$, use a subset of $`\lfloor1/p\rfloor`$ copies and charge all supplied copies, giving a constant fraction. Mixing with TPM itself can attenuate any coefficient to a desired value between zero and the attained value.

For full mean, set $`a^2=\alpha p/n`$, $`b^2=(1-\alpha)p/n^2`$ and solve $`\alpha(1-\alpha)=n(1-p)/[p(n-1)^2]`$ using the smaller root. For $`n=\lceil C/p\rceil`$ with fixed $`C\gt 4`$, the norm bound tends to $`C\alpha_C/2=1/[2(1-\alpha_C)]\lt 1`$, where $`\alpha_C(1-\alpha_C)=1/C`$. The quadratic construction by itself can give a nonzero limiting report rate on coherent states. The spin receiver improves both the copy bound and that continuity.

## Spin ladder and alternating bond split

Choose even $n$. In each block with spin $j$, index the magnetic levels by $`r=j-m`$ for $`r=0,\ldots,2j`$. The magnitude of the required off-diagonal matrix element between $r$ and $`r+1`$ is

```math
u_r=\frac{s}{n}\sqrt{(r+1)(2j-r)},\qquad u_{-1}=u_{2j}=0 .
```

The element is $`-u_r`$. We build it by directing a rank-one effect proportional to $`(|r\rangle-|r+1\rangle)(\langle r|-\langle r+1|)`$ to $E_+$ and its plus-sign counterpart to $E_-$. Let $`d_r=u_{r-1}+u_r`$, $`z_r=2m/n`$, and choose the signed diagonal spend

```math
t_r=\max(-d_r,\min(d_r,pz_r)),\qquad v_{-1}=0,\qquad v_r=t_r-v_{r-1}.
```

Assign bond coefficients $`(u_r+v_r)/2`$ and $`(u_r-v_r)/2`$ to the two effects. The recurrence makes the net diagonal spend $t_r$ at each level. To see that both coefficients are nonnegative, work from the top down to $`r=j`$. The available spend $d_r$ increases and $`pz_r`$ decreases on this half. Before their first crossing, $`t_r=d_r`$ and $`v_r=u_r`$. At the crossing index $a$, $`v_a=t_a-u_{a-1}`$ lies between $`-u_{a-1}`$ and $u_a$. If $`a+1\leq j`$, the next term satisfies $`v_{a+1}=u_{a-1}-2p/n\leq u_a`$ and is at least $`-u_a`$ since $`t_{a+1}\geq0`$ and $`v_a\leq u_a`$. The case $`a=0`$ uses $`u_{-1}=0`$. On each parity subsequence after the crossing, $`v_{r+2}=v_r-2p/n`$, so positive terms stay below the increasing bond magnitude. A negative term has magnitude at most the preceding positive term because $`t_r\geq0`$. At the center $`v_j=-v_{j-1}`$. Reflection using $`t_{2j-r}=-t_r`$ extends $`|v_r|\leq u_r`$ to the other half and gives $`v_{2j}=0`$. The spin-zero block has no bonds and uses the diagonal construction below.

## Common diagonal correction

Let $`b_\pm(m)=p(1/2\pm m/n)`$. The raw diagonal costs are $`(d_r\pm t_r)/2`$. The smallest common offset to the target diagonals $b_\pm$ dominating both raw diagonals is

```math
h_0(j,m)=\frac{\max\{d_r,p|z_r|\}-p}{2}.
```

At fixed $m$, denote by $`\mathbb E_m`$ the mean over spin multiplicities. If $`\mathbb E_m h_0\leq0`$, set the final diagonals to $`b_\pm+h_0-\mathbb E_m h_0`$. The additions to the raw effects are nonnegative, the diagonal difference is $`2pm/n`$ pointwise, and their layer averages are exactly $b_\pm$. Permutation invariance makes all computational-word diagonals in that energy layer identical. Thus the corrected effects meet both required laws.

The maximum bond weight $`u_*`$ is at most $`s(n+1)/(2n)`$. The row sum of absolute entries of the total effect is at most $`2p+4u_*`$. To obtain this, use $`h_0\geq-p/2`$, $`2h_0\leq d_r`$, and the bound $`d_r\leq2u_*`$ on both the raw diagonal sum and the absolute off-diagonal row sum. This is $`O(\sqrt p)`$ and leaves a positive zero effect in the weak-drive regime.

## Explicit finite budget

Take $`n=2\lceil1/p\rceil`$ for $`0\lt p\leq1/128`$, and set $`z=2|m|/n`$, $`\kappa=\sqrt{(1-p)/(np)}`$. In the layer with $`m\geq0`$, the spin variable is $`r=j-m`$. Reflection covers negative $m$. Then

```math
\frac{d_r}{p}=\kappa\left[\sqrt{r(z+(r+1)/n)}+\sqrt{(r+1)(z+r/n)}\right].
```

The budget is $`\mathbb E_m\max(d_r/p,z)\leq1`$. If $`z\leq\kappa^2`$, then $`d_r/p\geq d_0/p\geq z`$. The squared magnitudes of the two bonds have a conditional mean sum of $`s^2/n`$, because the traces of $`J_+J_-`$ and $`J_-J_+`$ count the two opposite sets of flippable spins. Cauchy–Schwarz gives $`\mathbb E_m d_r/p\leq\sqrt2\,\kappa\leq1`$.

Otherwise $`z\gt \kappa^2\geq1/3`$. Put $`k=n/2-m`$ and $`R=(1-z)/(1+z)`$. The spin multiplicities yield $`\Pr_m(r\geq l)=\binom{n}{k-l}/\binom{n}{k}\leq R^l`$. Indeed, the multiplicity of spin $j$ is $`\binom{n}{n/2-j}-\binom{n}{n/2-j-1}`$, from successive differences of magnetic-layer dimensions. The function $`\max(d_r/p,z)`$ is increasing in $r$, so it is bounded in mean by using a geometric variable with tail $`R^l`$ and extending the formula for $d_r$.

At $`r=0`$ the maximum equals $z$. At $`r\geq1`$ it equals $d_r/p$, since $`\kappa\geq1/\sqrt3`$ and $`(1+\sqrt2)\kappa\sqrt z\geq z`$. For $`r\geq1`$,

```math
d_r/p\leq\kappa\left[\sqrt z\,\{1+\sqrt2+(\sqrt3-1)(r-1)\}+\frac{2(r+1)}{\sqrt n}\right].
```

This uses concavity of the square roots and $`\sqrt{x+y}\leq\sqrt x+\sqrt y`$. Conditional on a geometric variable being at least one, $`\mathbb E(r-1)=R/(1-R)\leq1`$ and $`\mathbb E(r+1)\leq3`$. Hence the budget is bounded by $`z(1-R)+R[(9/4)\sqrt z+9/(2\sqrt n)]\leq1`$. The last step uses $`1+2z-(9/4)\sqrt z\geq47/128`$, $`n\geq256`$, and $`z(1-R)+R(1+2z)=1`$. The [asymptotic argument](asymptotics.md) sharpens the copy coefficient.

## Implementing the spin receiver

Apply a Schur transform to access the state with spin $j$. A sequential Clebsch–Gordan implementation retains the current spin state and a classical representation label. The effects are identity on multiplicities, so retaining their coherences is unnecessary. The largest live spin dimension is $`n+1`$.

Partition the neighbor bonds into their two alternating matchings. Choose each matching with probability $`2u_*`$, identify the two-level subspace, and measure its two balanced superpositions. For the corresponding sign, report the work label with probability equal to its bond coefficient divided by $`u_*`$. The remaining report is zero. Use a separate branch of weight $`2p+2u_*`$ for the diagonal corrections, measured in the $`j,m`$ basis and sampled with their scaled probabilities. This branch weight bounds the diagonal filler sum since $`2h_0\leq d_r`$ and $`-2\mathbb E_m h_0\leq p`$. The total branch probability is at most $`2p+6u_*\lt 1`$ in the weak regime. Every trial still consumes a whole block. This gives an ideal implementation with $`O(\log n)`$ persistent quantum memory. A gate-level finite-precision implementation would approximate the effect probabilities.
