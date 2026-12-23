# Model and theorems

Use the energy gap as the unit of work. Let $`H=|1\rangle\langle1|`$ and fix the known stroke

```math
\begin{aligned}
U_p&=\sqrt{1-p}\,I+i\sqrt p\,Y,\\
D&=U_p^\dagger H U_p-H=pZ-sX,\\
s&=\sqrt{p(1-p)}.
\end{aligned}
```

The input is $n$ independently and identically prepared copies of an arbitrary unknown qubit state $`\rho`$. The device receives the energy basis and drive parameters as classical descriptions. It implements a positive operator-valued measure (POVM) that may depend on the drive. Every trial consumes its full supplied block. In the three-outcome version the receiver returns one of $`\{-1,0,+1\}`$. Control is ideal and unrestricted. The resource is the number of input copies per work report.

## Exact calibration and exact mean

For an energy-diagonal input, the initial energy measurement, the drive and the final energy measurement give work $+1$ with probability $`p\rho_{00}`$, work $-1$ with probability $`p\rho_{11}`$, and zero with probability $`1-p`$. The label zero includes both equal-energy transitions. Require the effects $`E_\pm,E_0`$ to reproduce these probabilities on every diagonal state. For an arbitrary state require

```math
\mathrm{Tr}\!\left[(E_+-E_-)\rho^{\otimes n}\right]=\mathrm{Tr}(D\rho).
```

This fixes the mean of the reported distribution on coherent inputs. The actual receiver determines higher moments. The label concerns the work on an individual system. The receiver uses the given description of the drive and presumes calibrated measurement control.

## Copy requirements for the three work values

Write $`n_{\min}(p)`$ for the least block size meeting both conditions. Let $`h=\lfloor n/2\rfloor`$. Every feasible block obeys $`p\gt[\binom{2h}{h}/4^h]^2`$ for $`0\lt p\lt1`$. The [common limit theorem](common_limit.md) gives the optimal leading cost as the drive weakens,

```math
\lim_{p\downarrow0}p\,n_{\min}(p)=C_*,
\qquad 2/\pi\le C_*\le1 .
```

The constant has a [variational formula](common_limit.md#a-family-of-diagonal-tests). The receiver proving sufficiency can have [frequent nonzero reports](polar_receiver.md#how-frequently-do-the-labels-differ) on coherent inputs. If a uniformly vanishing report frequency is required, the following constructions supply it.

Every $`0\lt p\leq1/128`$ admits an explicit receiver at $`n=2\lceil1/p\rceil`$. The [spectral and bond mixture](hybrid_receiver.md) admits an even block size asymptotic to $`9/(8p)`$ for sufficiently small $p$. The [bond receiver alone](asymptotics.md) gives the coefficient $`\pi/2`$. These receivers have nonzero-report probability $`O(\sqrt p)`$ uniformly in the input. The product of top eigenstates of $D$ has exact mean $`\sqrt p`$, so some input forces a nonzero-report probability at least $`\sqrt p`$.

At zero drive the device outputs zero using one copy. At $`p=1`$, measuring $Z$ on one copy with labels $+1$ and $-1$ is exact. For $`0\lt p\lt 1`$ a two-copy receiver is possible precisely for $`1/3\leq p\leq2/3`$. The [finite optimization](spin_program.md) gives this characterization.

## Recording both energy labels

A stronger task asks for one ordered pair of bits. Its initial and final marginals must match the two separate measurements of $`H`$ and $`U_p^\dagger H U_p`$ on the input state. On diagonal inputs all four joint probabilities must match TPM, including the split between 00 and 11. Subtracting the labels then gives the three work values with the required mean. The reverse step can fail because [each part of the zero effect must be positive](spin_program.md#separately-calibrated-energy-marginals).

For $`q=\min(p,1-p)\gt0`$, the [joint receiver](joint_receiver.md) works for every even $`n\ge24/q`$. Writing $`n_{\mathrm{pair}}(p)`$ for the minimum, the [common limit](common_limit.md) gives $`q\,n_{\mathrm{pair}}(p)\to C_*`$ as $`q\downarrow0`$. In particular $`n_{\mathrm{pair}}(p)/n_{\min}(p)\to1`$ as $`p\downarrow0`$. At $`p=0,1`$ a single initial energy reading fixes both labels. For $`p\gt1/2`$ the proof temporarily swaps the final labels, so the rare event at the near-swap end is agreement in the original record.

The joint theorem also covers any known pair of nondegenerate qubit energy bases, with the final basis pulled back through a known unitary. Applying the physical energy values to the returned labels gives the unmeasured mean energy change even if the gaps differ. The guarantee concerns the outcome law of one system inferred from many identical preparations.

## Subcritical coherence

Consider the exact linear score $`p\mathrm{Tr}(Z\rho)-c\mathrm{Tr}(X\rho)`$ on all inputs, subject to exact TPM calibration. For $`n\geq2`$ and small $p$, the largest fraction $`c/s\in[0,1]`$ scales as $`\Theta(\min\{\sqrt{np},1\})`$. The [converse](converse.md) bounds every candidate linear score. The [quadratic receiver](receivers.md#quadratic-receiver) attains the order. The common coefficient above concerns recovery of the entire coherent term. The optimal interpolation at a prescribed partial fraction remains a separate question.
