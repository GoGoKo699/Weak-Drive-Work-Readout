# A copy lower bound by trace norm

## Symmetry pins the first moment

Average each effect over permutations of the copies. This preserves its probability on every $`\rho^{\otimes n}`$, its positivity, and the identity sum. The permutation-invariant operators have a Pauli basis indexed by four occupation counts, one for each of $I,X,Y,Z$. An orbit sum with nonidentity counts $a,b,c$ has a product-state expectation proportional to $`x^a y^b z^c`$, where $`(x,y,z)`$ is the Bloch vector. A polynomial that vanishes for every Bloch vector vanishes on an open set, so each coefficient vanishes. Equality of the expectations therefore implies equality of the symmetric operators.

The exact mean condition now forces

```math
M=E_+-E_-=\frac1n\sum_{i=1}^{n}D_i.
```

The argument applies after averaging regardless of how the original receiver uses ancillas, intermediate measurements or feedback.

## Calibration at the maximally mixed state

At $`\rho=I/2`$, the total probability of nonzero outcomes is $p$. Positivity and the trace-norm triangle inequality give

```math
p=2^{-n}\mathrm{Tr}(E_++E_-)\geq2^{-n}\|E_+-E_-\|_1
=\sqrt p\,\frac{\mathbb E|S_n|}{n}.
```

Here $S_n$ is the sum of $n$ fair signs. The last equality uses the eigenvalues $`\pm\sqrt p`$ of $D$ and commutation across copies.

With $`\mathrm{sgn}(0)=0`$, exchangeability gives $`\mathbb E|S_n|/n=\mathbb E[\epsilon_1\mathrm{sgn}(S_n)]`$. Condition on the other signs. For odd $n$ only zero sum contributes. For even $n$ the sums $+1$ and $-1$ each contribute with weight one half. Both give $`r_n=\binom{2\lfloor n/2\rfloor}{\lfloor n/2\rfloor}4^{-\lfloor n/2\rfloor}`$. Stirling's approximation gives $`r_n\sim\sqrt{2/(\pi n)}`$, and hence $`\liminf_{p\downarrow0}p\,n_{\min}(p)\geq2/\pi`$.

For a linear score with coefficient $c$ in place of $s$, the eigenvalue magnitude is $`\sqrt{p^2+c^2}`$. The same proof gives $`|c|\leq p\sqrt{r_n^{-2}-1}`$.

For $`0\lt p\lt1`$ the finite copy inequality is strict. At equality, testing $M$ against its sign gives
$`\mathrm{Tr}[(I-\mathrm{sgn} M)E_+]+\mathrm{Tr}[(I+\mathrm{sgn} M)E_-]=0`$.
Positivity forces the two effects to live in the positive and negative spectral subspaces of $M$, respectively. Hence $`F=E_++E_-=|M|`$. The state $`|0\rangle^{\otimes n}`$ has mean $p$ and has nonzero overlap with the negative product eigenvector of $M$ because $s$ is nonzero. Its expectation of $`|M|`$ is strictly larger than $p$, contrary to TPM calibration.

## Probability of nonzero work

Choose the top eigenstate of $D$ as the one-copy input. Its exact mean work is $`\sqrt p`$. Since the absolute value of each label is at most one, $`\Pr(|W|=1)\geq\sqrt p`$. The constructed receiver meets this bound in order, uniformly over the input state.
