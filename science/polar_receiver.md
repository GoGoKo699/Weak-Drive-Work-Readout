# A joint measurement near full polarization

The hardest layer for leaving both marginals intact can be just one excitation away from a pole. In the [common copy limit](common_limit.md), $`np\to c`$ with $`c\gt C_*\ge2/\pi`$. At that layer, the raw two-site rule inside the spin construction would give probability $`(1-p)/n^2`$ for the change 10, exceeding the target $`p/n`$ when $`c\lt1`$ and $`n`$ is large. We remove a positive matrix shared by both changes, then restore its weight to both unchanged outcomes. This keeps every row and column sum fixed.

## Two measured sites

Use a spin $`j`$ with $`N=2j`$ and $`x=N/n\ge0.999`$. Identify its magnetic vector at $`m=j-r`$ with the symmetric $`N`$-qubit vector $`e_r`$ of weight $`r`$. Measure the initial projector on one site and the final projector on another. Write $`G_{ib}`$ for these effects compressed to the symmetric subspace. Use final basis vectors $`(\sqrt{1-p},\sqrt p)`$ and $`(-\sqrt p,\sqrt{1-p})`$.

For $`0\le l\le N-1`$ define

```math
\begin{aligned}
u_l&=\sqrt{(N-l)/N}\,e_l,\\
w_l&=\sqrt{(l+1)/N}\,e_{l+1},\\
d_l&=\sqrt{1-p}\,u_l+\sqrt p\,w_l,\\
b_l&=-\sqrt p\,u_l+\sqrt{1-p}\,w_l.
\end{aligned}
```

The first two vectors contain the amplitudes for the final site to have started in zero or one when the other $`N-1`$ sites have $`l`$ excitations. In that group the initial site is one with probability $`l/(N-1)`$, by symmetry. Thus

```math
\begin{aligned}
G_{10}&=\sum_l \frac{l}{N-1}d_l d_l^\dagger,\\
G_{01}&=\sum_l \frac{N-1-l}{N-1}b_l b_l^\dagger .
\end{aligned}
```

The complementary weights give $`G_{00}`$ on the $`d_l`$ vectors and $`G_{11}`$ on the $`b_l`$ vectors. These definitions specify the raw matrices before the common subtraction.

## A positive subtraction at each end

Set $`\eta=3/8`$. Define coefficients by

```math
\begin{aligned}
a_1&=\sqrt{\frac N{(1-p)(N-1)}},\\
a_2&=-\sqrt{\frac{2N}{p(N-1)(N-2)}},\\
t_1&=-\sqrt{\frac N{p(N-1)}},\\
t_2&=\sqrt{\frac p{1-p}}\,a_2.
\end{aligned}
```

Expanding in the three levels $`e_1,e_2,e_3`$ gives the same vector in the two bases,

```math
v=a_1d_1+a_2d_2=t_1b_1+t_2b_2,
\qquad \langle e_1,v\rangle=1 .
```

We claim that $`\eta vv^\dagger/N`$ fits below the $`l=1,2`$ summands alone in each change effect. Indeed for $`v=\sum_l c_l y_l`$, weighted Cauchy–Schwarz gives

```math
vv^\dagger\preceq
\left(\sum_l |c_l|^2/\lambda_l\right)
\sum_l\lambda_l y_l y_l^\dagger
```

for positive weights $`\lambda_l`$. The two required bounds are

```math
\begin{aligned}
\eta\frac{N-1}{N}
 \left(a_1^2+\frac{a_2^2}2\right)&\le1,\\
\eta\frac{N-1}{N}
 \left(\frac{t_1^2}{N-2}+\frac{t_2^2}{N-3}\right)&\le1 .
\end{aligned}
```

Along any subsequence with $`N/n\to x_0\in[0.999,1]`$ the left sides converge to $`\eta(1+1/(cx_0))`$ and $`\eta/(cx_0)`$. Both are strictly below one even at $`c=2/\pi`$. Compactness gives the bounds for all supported spins once $`n`$ is sufficiently large.

Let $`S e_r=(-1)^r e_{N-r}`$. This simultaneous reversal swaps both binary outcomes. It exchanges $`d_l`$ and $`b_{N-1-l}`$ up to a sign, so the reflected subtraction uses only indices $`N-2,N-3`$ in each change effect. Those summands are disjoint from $`1,2`$ for $`N\ge6`$. Hence both subtractions fit together. Set

```math
L=\frac{\eta}{N}
 (vv^\dagger+Svv^\dagger S^\dagger).
```

Subtract $`L`$ from $`G_{10},G_{01}`$ and add it to $`G_{00},G_{11}`$. Multiply all four results by $`x`$ and add $`\delta_j I=(1-x)I/2`$ to each unchanged effect. This completes the provisional polar rule. Symmetry makes each compressed site projector its empirical average on $`N`$ sites. Scaling and adding the two reserves therefore gives initial and final effects $`A=I/2-J_z/n`$ and $`B=A+M_j`$. Each unchanged effect dominates $`\delta_j I`$.

## Minority budget

For $`m\ge0`$ let $`r=j-m`$ and $`k=n/2-m`$. The 10 diagonal before the subtractions and after scaling by $`x`$ is at most $`r/n`$, the scaled initial one probability. At $`r=1`$ it is exactly $`(1-p)/n`$ because the other site must start in zero when the initial one is detected. The subtraction therefore leaves at most $`(1-\eta)/n`$ at $`r=1`$, zero at $`r=0`$, and at most $`r/n`$ elsewhere. Reflection gives the same bounds for 01 when $`m\lt0`$, with $`r=j-|m|`$ and $`k=n/2-|m|`$.

For example, when $`k=1`$ only the top spin has $`r=1`$, with multiplicity one among $`n`$ vectors. The other spin has $`r=0`$. Hence for all sufficiently large $`n`$ the provisional 10 probability in this positive layer drops from $`(1-p)/n^2`$ to $`(1-p-\eta)/n^2`$. See the [numerical example](../learning/WATROUS_BRIDGE.md#the-price-of-keeping-the-two-zero-histories).

In a layer with $`z=2|m|/n\ge0.998`$, put $`u=k/n\le0.001`$ and $`t=k/(n-k+1)`$. The [spin multiplicities](receivers.md#explicit-finite-budget) give $`\Pr_m(r\ge l)\le t^l`$. Extend the minority upper envelope to all spins of the layer, even those using other branches. The mean of this envelope times $`n`$ is bounded by

```math
\begin{aligned}
(1-\eta)t+2t^2+\sum_{l\ge3}t^l
&=(1-\eta)t+\frac{t^2(2-t)}{1-t}\\
&\le 0.629\,u.
\end{aligned}
```

The last inequality uses $`t\le u/0.999`$ and $`t\le1/999`$. For instance the coefficient is bounded by $`(5/8+2/998)/0.999`$. This is smaller than $`2/\pi`$. The target minority probability is $`pu`$, and $`np\ge c`$ in the construction. Thus the provisional minority budget holds even if $`k`$ stays fixed as $`n`$ grows. At $`k=0`$ it holds with equality.

In more detail the normalized sum of changes on a level is $`z`$ plus twice the minority diagonal divided by $`p`$. The envelope hence gives a whole-layer bound

```math
z+(1-z)\frac{0.629}{c}
```

for its mean, strictly below one for $`z\lt1`$. This is the polar estimate used in the [mixture proof](common_limit.md#combining-the-layers). When weights vary within a layer the proof passes them through the limit using the geometric tail.

## How frequently do the labels differ?

The copy limit alone allows frequent changes on coherent inputs. For $`|+\rangle^{\otimes n}`$ in the chosen phase convention, only the top spin occurs. The two raw site readings are independent, with a fair initial bit, so the change probability is $`1/2`$. As $`np\to c`$ the vector $`v`$ has bounded norm. The subtractions change the probability by $`O(1/n)`$, and the final layer correction vanishes on this spin since $`\delta_{n/2}=0`$. Thus the probability tends to $`1/2`$.

The [finite joint receiver](joint_receiver.md#how-often-do-the-aligned-labels-differ) gives a uniform $`O(\sqrt p)`$ change probability near the identity. The optimal leading copy cost under that additional requirement remains open.
