# Asymptotic copy coefficient

The [spin receiver](receivers.md) normalizes whenever every magnetic layer obeys $`\mathbb E_m\max(d_r/p,z)\leq1`$. Fix any $`C\in(\pi/2,2]`$ and take $`n=2\lceil C/(2p)\rceil`$. In the limit $`np\to C`$. The outer-layer argument for $`z\gt \kappa^2`$ still applies. For all sufficiently small $p$ we have $`1/\sqrt3\leq\kappa\leq4/5`$. The geometric conditional bound becomes

```math
\mathbb E_m\max(d_r/p,z)\leq z(1-R)+R\big[(21/8)\sqrt z+(24/5)/\sqrt n\big]\leq1 .
```

The coefficient uses $`(4/5)(\sqrt2+\sqrt3)\leq21/8`$. The margin $`1+2z-(21/8)\sqrt z\geq71/512`$ suffices as $`n\to\infty`$.

For the central layers $`z\leq\kappa^2`$, the budget is $`\mathbb E_m d_r/p\leq1`$. Along any sequence of central layers a subsequence of $z$ has a limit. Consider its two possible regimes.

## Positive limiting polarization

If $`z\to z_0\gt 0`$, the exact binomial spin tail converges to a geometric tail $`[(1-z_0)/(1+z_0)]^l`$ at all integers $l$. The first moments of $`d_r/p`$ converge as well: its layer second moment is at most $`2\kappa^2`$ uniformly. Let $G$ be this geometric variable, let $B$ be an independent fair bit, and put $`Y=2z_0(G+B)`$. For $`t\geq0`$,

```math
\mathbb E e^{-tY}=\frac{z_0}{z_0+\tanh(z_0t)}\geq\frac1{1+t}.
```

The right side is the Laplace transform of a mean-one exponential variable. The integral
$`\sqrt y=(2\sqrt\pi)^{-1}\int_0^\infty(1-e^{-ty})t^{-3/2}\,dt`$
gives $`\mathbb E\sqrt Y\leq\sqrt\pi/2`$. The limiting mean diagonal spend is

```math
\sqrt{z_0/C}\,\mathbb E(\sqrt G+\sqrt{G+1})
=\sqrt{2/C}\,\mathbb E\sqrt Y
\leq\sqrt{\pi/(2C)}\lt 1 .
```

## Polarization tending to zero

For $`z\to0`$ set $`W=2r(2m+r)/n`$. For a fixed positive threshold $w$, choose the smallest integer $`l`$ with $`2l(2m+l)/n\geq w`$. Here $`l=O(\sqrt n)`$, $`(m+l)/n\to0`$, and successive thresholds differ by a quantity tending to zero. The exact log tail is

```math
\log\Pr_m(r\geq l)=\sum_{a=0}^{l-1}
\log\frac{n/2-m-a}{n/2+m+a+1}
=-\frac{2l(2m+l)}{n}+o(1).
```

The accumulated quadratic remainder is $`O(l(m+l+1)^2/n^2)=o(1)`$, since $`l(m+l)/n`$ remains bounded. Thus $W$ converges in distribution to the mean-one exponential. The ladder formula gives $`d_r/p`$ converging in distribution to $`\sqrt{2W_\infty/C}`$. The terms involving $`(j+m)/n`$ and $`(j-m)/n`$ inside its two square roots vanish in probability, since $`m/n\to0`$ and the transformed spin tail is tight. The uniform second moment bound again gives convergence of the first moment. Its limit is $`\sqrt{\pi/(2C)}\lt 1`$.

If a central budget failed at arbitrarily small $p$, choose a sequence of violating layers and pass to one of these two subsequences. Each yields a limiting mean strictly below one. This contradiction proves the necessary uniform bound for all sufficiently small $p$. Above $`C=2`$ one can use the $`C=2`$ receiver and discard the excess copies while still charging the full block. The construction therefore gives $`\limsup_{p\downarrow0}p\,n_{\min}(p)\leq\pi/2`$ and retains the uniform nonzero-report bound.

The [spectral and bond mixture](hybrid_receiver.md) improves the asymptotic coefficient to $`9/8`$ while retaining the same vanishing-report order.
