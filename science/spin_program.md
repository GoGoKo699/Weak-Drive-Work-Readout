# Exact spin-block program

## Primal and dual

For any integer $n$, write $`M_j`$ for the restriction of $`M=n^{-1}\sum_i D_i`$ to spin $j$. Permutation symmetry puts the effects in the direct sum of spin-block operators, repeated on each multiplicity space. They may be taken real by averaging with entrywise complex conjugation in a real Clebsch–Gordan basis.

Let $`F_j=E_{+,j}+E_{-,j}`$. Let $`\mathcal W_m(F)`$ be the weighted average of $`(F_j)_{m,m}`$ over the spin multiplicities at fixed $m$. The optimization is

```math
\begin{aligned}
\text{minimize}\quad &t\\
\text{subject to}\quad &F_j\pm M_j\succeq0\quad\text{for both signs},\\
&tI_j-F_j\succeq0\quad\text{for each }j,\\
&\mathcal W_m(F)=p\quad\text{for every }m.
\end{aligned}
```

There is an exact three-outcome receiver if and only if this program has value at most one. Necessity follows from the [unique symmetric mean effect](converse.md). To see why calibration gives every constraint $`\mathcal W_m(F)=p`$, write the diagonal product input probabilities as $`x^{n-k}(1-x)^k`$ for each word with $k$ ones and ground population $x$. The Bernstein basis of degree $n$ is linearly independent, so agreement for all $x$ fixes the trace of $F$ in each layer. Sufficiency follows by taking $`E_{\pm,j}=(F_j\pm M_j)/2`$ and $`E_{0,j}=I_j-F_j`$.

With positive semidefinite multipliers $`A_j,B_j,C_j`$ and free multipliers $`y_m`$, a dual is

```math
\begin{aligned}
\text{maximize}\quad &\sum_j \mathrm{Tr}[(A_j-B_j)M_j]-p\sum_m y_m\\
\text{subject to}\quad &\sum_j\mathrm{Tr}(C_j)=1,\\
&A+B=C+\mathcal W^*(y),\\
&A_j,B_j,C_j\succeq0.
\end{aligned}
```

Here $`\mathcal W^*`$ uses the unweighted sum of spin-block trace pairings. The equations follow by eliminating $F_j$ and $t$ in the Lagrangian. Setting $y=0$ and $A=B=C/2$ with positive definite $C_j$ and normalized total trace gives strict dual feasibility. When the primal is feasible, the two values agree. Primal attainment follows from $`0\preceq F_j\preceq tI_j`$ at bounded $t$.

## Relaxed dual certificate by a mixture of energy layers

Dropping $`F\preceq I`$ gives a useful converse that still enforces the mean and the exact diagonal calibration. For each $m$ let $`P_m`$ be the full energy-layer projector, $`d_m=\mathrm{Tr} P_m`$, and let $w$ be any probability vector on the layers. Put $`T=\sum_mw_m P_m/d_m`$. The relaxed problem is feasible if and only if

```math
\sup_w\|\sqrt T\,M\sqrt T\|_1\leq p .
```

To prove this, first minimize $`\mathrm{Tr}(TF)`$ over $`F\succeq\pm M`$. Congruence by $`\sqrt T`$ bounds the trace below by the trace norm. For invertible $T$ that bound is attained by pulling back the absolute value of $`\sqrt T\,M\sqrt T`$. For singular $T$ use $`T+\varepsilon I`$ and continuity to obtain the same infimum. The feasible upper bounds on the vector of layer averages form an upper-closed convex set. It is closed because bounding all those coordinates bounds $`\mathrm{Tr}F`$, and $F$ is positive. A separating vector for a missing point whose coordinates all equal $p$ has nonnegative entries and can be normalized to $w$. It follows that the trace-norm condition is sufficient to find $`\mathcal W_m(F)\leq p`$. Add the positive scalar shortfalls on the energy layers to attain every equality. This last step is for the relaxed problem. The full dual retains the cap $`F\preceq I`$.

## Two identical copies

For $`0\lt p\lt 1`$, write $`u=s/\sqrt 2`$. In the triplet basis ordered by $`m=1,0,-1`$, the pure energy-state calibration forces the last row and column of $E_+$ and the first row and column of $E_-$ to vanish. The fixed first moment then gives

```math
E_+^{(1)}=\begin{pmatrix}p&-u&0\\-u&a&0\\0&0&0\end{pmatrix},\qquad
E_-^{(1)}=\begin{pmatrix}0&0&0\\0&a&u\\0&u&p\end{pmatrix}.
```

The singlet effects have equal scalar values $b$, with $`a+b=p`$ from the magnetic-zero layer. Positivity of $E_\pm$ requires $`a\geq(1-p)/2`$. The zero effect in the triplet has endpoint diagonals $`1-p`$, and its Schur complement at the middle gives $`a\leq(1-p)/2`$. Thus $`a=(1-p)/2`$ and $`b=(3p-1)/2`$. The singlet requires $`0\leq2b\leq1`$, which gives precisely $`1/3\leq p\leq2/3`$.

## Separately calibrated energy marginals

Suppose the output must give initial and final energy labels with their unperturbed marginal statistics on all states, and their full TPM joint statistics on diagonal states. Let $`Q`$ count initial ground states among the copies. After symmetrization, [Pauli orbit uniqueness](converse.md#symmetry-pins-the-first-moment) fixes the initial ground-energy marginal effect to $`Q/n`$. The final marginal then follows from the exact work mean. The zero-work effects must be $`Q/n-E_+`$ and $`I-Q/n-E_-`$. The stronger problem is therefore the same program with two extra operator inequalities

```math
E_+\preceq Q/n,\qquad E_-\preceq I-Q/n.
```

At two copies throughout the exact interval, each residual triplet block has determinant zero and nonnegative diagonal entries. For the plus residual, the nonzero block is $`\left(\begin{smallmatrix}1-p&u\\ u&p/2\end{smallmatrix}\right)`$. Each residual singlet value is $`(2-3p)/2`$. Thus the stronger task recovers the established two-copy interval too.

The alternating receiver at $`np\to2`$ provides a boundary for this particular construction. At top spin $`j=n/2`$, consider the two levels one and two steps from the positive pole. The minority effect $E_-$ must fit beneath $`I-Q/n`$. The two residual diagonals divided by $p$ tend to $`(2-\sqrt2)/4`$ and $`1-\sqrt6/4`$, and the off-diagonal magnitude divided by $p$ tends to $`\sqrt2/4`$. These follow from $`d_r/p\to(\sqrt r+\sqrt{r+1})/\sqrt2`$, $`v_0/p\to1/\sqrt2`$, $`v_1/p\to1-1/\sqrt2`$, and the vanishing normalized mean correction within the two fixed-distance energy layers. The residual determinant divided by $p^2$ tends to

```math
\frac{(2-\sqrt2)(4-\sqrt6)}{16}-\frac18\lt 0 .
```

The actual three-outcome effect remains positive. This minor rules out splitting its zero label into the two exact energy marginals at that budget. The [joint receiver](joint_receiver.md) meets the stronger constraints at the same inverse-probability order. It reserves a positive operator in each unchanged outcome before applying a common diagonal correction. The [common limit theorem](common_limit.md) uses weighted positive parts and a [joint correction at high spin](polar_receiver.md) to attain the optimal leading coefficient for both tasks.
