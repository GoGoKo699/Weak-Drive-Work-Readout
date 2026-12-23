# A spectral and bond receiver

For work measurements with uniformly rare reports, a spin-dependent mixture improves the asymptotic upper coefficient to $`9/8`$. It retains the exact mean, exact two-point calibration and a uniform $`O(\sqrt p)`$ nonzero-report probability. The explicit finite-budget guarantee remains in the [bond construction](receivers.md).

Fix $`C=9/8`$ and take $`n=2\lceil C/(2p)\rceil`$. Write $`M_j`$ for the required mean operator on the spin-$`j`$ block. The two pairs of positive effects used below each have difference $`M_j`$.

- The spectral pair is $`(|M_j|\pm M_j)/2`$. The diagonal of its sum is denoted $`f_{\mathrm s}(j,m)`$.
- The bond pair uses the alternating split and the minimal common correction $`h_0(j,m)`$ from the [bond construction](receivers.md). Stop before subtracting its conditional mean. The diagonal of its sum is $`f_{\mathrm b}(j,m)=\max(d_r,p|2m/n|)`$ in the notation there.

Let $`\chi`$ be the function that is zero up to $`3/4`$, one from $`77/100`$ onwards, and linear between. In each block mix the spectral pair with the bond pair, using bond weight $`\chi(2j/n)`$. Write $`f(j,m)`$ for the diagonal of the resulting sum. We show $`\mathbb E_m f\leq p`$ in every magnetic layer for sufficiently small $`p`$. Adding $`(p-\mathbb E_m f)/2`$ to both diagonals on that layer then gives layer means $`p(1/2\pm m/n)`$ and leaves the exact difference. The final sum has norm $`O(\sqrt p)`$. Indeed, the spectral sum has norm at most $`\sqrt p`$, the unnormalized bond sum has absolute row sums at most $`p+4u_*`$ with $`u_*\leq s(n+1)/(2n)`$, and the final common additions total at most $`p`$. Thus the leftover zero effect is positive and the stated report bound holds.

The [common copy law](common_limit.md) lowers the sufficient asymptotic coefficient to at most one for exact calibration and mean alone. Its different [change frequency](polar_receiver.md#how-frequently-do-the-labels-differ) on coherent inputs explains the usefulness of this mixture.

## Spectral diagonal budget

For this estimate write $`z=2|m|/n`$. Negating $`m`$ leaves the diagonal of $`|M|`$ unchanged, by simultaneous reversal of the collective $`X`$ and $`Z`$ axes. For $`m\geq0`$, the mean spectral diagonal divided by $`p`$ is the spectral expectation of the absolute value of

```math
M/p=Z_{\mathrm{av}}-\kappa X_{\mathrm{sum}}/\sqrt n,
\qquad
Z_{\mathrm{av}}=\frac1n\sum_i Z_i,
\quad X_{\mathrm{sum}}=\sum_i X_i,
\quad\kappa=\sqrt{(1-p)/(np)},
```

in any computational word of that layer. For a sequence of layers with $`z\to z_0`$, this spectral measure converges in distribution to $`z_0+C^{-1/2}G`$, where $`G`$ is standard normal. To see this, expand a fixed moment into words in the two displayed operators. For a word containing $`a`$ factors of $`X_{\mathrm{sum}}/\sqrt n`$, expand the $`X`$ factors into individual bit flips. A diagonal term can survive only if every flipped index occurs an even number of times. Thus there are at most a constant depending on $`a`$ times $`n^{a/2}`$ surviving index lists. On each such path, any diagonal factor $`Z_{\mathrm{av}}`$ equals $`z`$ up to $`2a/n`$. Replacing all the diagonal factors along these paths by $`z`$ incurs an error of order $`1/n`$ for each fixed moment, uniformly in the layer. The resulting moments are those of a shift of the normalized sum of independent fair signs, with a coefficient tending to $`C^{-1/2}`$. Convergence of these moments to the moment-determinate normal law gives convergence in distribution. The second moments are bounded uniformly, so expectations of absolute values converge as well.

The limiting spectral expectation is increasing for nonnegative $`z_0`$. At $`z_0=77/100`$, put $`a=Cz_0^2/2\lt0.334`$. The Gaussian integral gives the expectation as $`\sqrt{2/(\pi C)}[e^{-a}+2a\int_0^1e^{-at^2}\,dt]`$. Upper Taylor bounds through fourth and second order for the two exponentials, respectively, bound it by

```math
\sqrt{2/(\pi C)}
\left(1+a-\frac{a^2}{6}+\frac{a^3}{30}+\frac{a^4}{24}\right)
\lt 0.753\cdot1.318\lt1.
```

The polynomial is increasing on this interval and the first factor uses $`\pi\gt3.14`$. The subsequence argument therefore gives a fixed slack below one in the spectral budget uniformly for $`z\leq77/100`$ and small enough $`p`$.

## Bond diagonal budget

Consider $`z\geq3/4`$. As in the [finite budget](receivers.md#explicit-finite-budget), use the conditional spin tail bound $`\Pr_m(r\geq l)\leq R^l`$ with $`R=(1-z)/(1+z)\leq1/7`$. Since $`\max(d_r/p,z)`$ increases in $`r`$, we can use a geometric variable with this tail. Its $r=0$ contribution uses $`d_0/p=\kappa\sqrt z`$. For $`r\geq1`$, the maximum equals $`d_r/p`$ for sufficiently small $`p`$, since $`(1+\sqrt2)\kappa\sqrt z\geq z`$. The bound

```math
d_r/p\leq\kappa\left[\sqrt z\{1+\sqrt2+(\sqrt3-1)(r-1)\}+\frac{2(r+1)}{\sqrt n}\right]
```

has a uniform geometric mean error term of order $`R/\sqrt n`$ from its last summand. If $`z\leq\kappa^2`$, the geometric mean bound is consequently

```math
\kappa\sqrt z(1+B R)+O(R/\sqrt n),\qquad
B=\sqrt2+(\sqrt3-1)/6.
```

The function $`\sqrt z(1+B(1-z)/(1+z))`$ decreases on $`[3/4,1]`$. The sign of its derivative is that of $`1+B+(2-4B)z+(1-B)z^2`$, which is negative on this interval. Using $`B\lt1.537`$, the squared envelope at $`z=3/4`$ is less than $`1.116\lt C`$. Since $`\kappa\leq1/\sqrt C`$, this part of the bond budget has a fixed slack.

For $`z\gt\kappa^2`$, the mean bound instead is

```math
z(1-R)+R\left[\kappa\sqrt z\{1+\sqrt2+(\sqrt3-1)/6\}+O(n^{-1/2})\right].
```

The bracket is at most $`2.4+O(n^{-1/2})`$ since $`\kappa\leq1/\sqrt C`$. For every $`z\geq3/4`$ this is below $`1+2z`$ when $`n`$ is sufficiently large. The identity $`z(1-R)+R(1+2z)=1`$ proves the uniform budget, including layers arbitrarily close to the poles. At the overlap $`3/4\leq z\leq77/100`$, the first case applies for all small enough $`p`$, so the bond budget has a fixed slack there as well.

## Mixture and layer averages

For $`z\geq7/10`$, the geometric tail bounds $`\mathbb E_m(j-|m|)`$ uniformly. The Lipschitz property of $`\chi`$ shows that replacing $`\chi(2j/n)`$ by $`\chi(z)`$ in the normalized layer average changes it by $`O(n^{-1/2})`$, since both normalized base diagonals are bounded pointwise by $`O(\sqrt n)`$. For $`z\leq7/10`$, only spins with $`2j/n\geq3/4`$ can have nonzero bond weight. Their conditional probability is $`O(1/n)`$ from $`\mathbb E_m[j(j+1)-m^2]=n/2`$, the sum of the two transverse second moments on any computational word. This gives the same $`O(n^{-1/2})`$ error in that range.

The fixed spectral and bond slacks therefore control every layer with $`z\leq77/100`$. For $`z\geq77/100`$, all compatible spins satisfy $`2j/n\geq z`$ and have bond weight exactly one, so the edge budget needs no uniform-slack approximation. This establishes $`\mathbb E_m f\leq p`$ throughout and proves $`\limsup_{p\downarrow0}p\,n_{\min}(p)\leq9/8`$.
