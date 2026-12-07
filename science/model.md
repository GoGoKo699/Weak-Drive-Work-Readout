# Model and theorems

Use the energy gap as the unit of work. Let $`H=|1\rangle\langle1|`$ and fix the known stroke

```math
U_p=\sqrt{1-p}\,I+i\sqrt p\,Y,\qquad D=U_p^\dagger H U_p-H=pZ-sX,\qquad s=\sqrt{p(1-p)}.
```

The input is $n$ independently and identically prepared copies of an arbitrary unknown qubit state $`\rho`$. The device receives the energy basis and drive parameters as classical descriptions. It implements a positive operator-valued measure (POVM) that may depend on the drive. Every trial consumes its full supplied block and returns one of $`\{-1,0,+1\}`$. Control is ideal and unrestricted. The resource is the number of input copies per work report.

## Exact calibration and exact mean

For an energy-diagonal input, the initial energy measurement, the drive and the final energy measurement give work $+1$ with probability $`p\rho_{00}`$, work $-1$ with probability $`p\rho_{11}`$, and zero with probability $`1-p`$. The label zero includes both equal-energy transitions. Require the effects $`E_\pm,E_0`$ to reproduce these probabilities on every diagonal state. For an arbitrary state require

```math
\mathrm{Tr}\!\left[(E_+-E_-)\rho^{\otimes n}\right]=\mathrm{Tr}(D\rho).
```

This fixes the mean of the reported distribution on coherent inputs. The actual receiver determines higher moments. The label concerns the work on an individual system. The receiver uses the given description of the drive and presumes calibrated measurement control.

## Copy requirements

Write $`n_{\min}(p)`$ for the least block size meeting both conditions. Let $`h=\lfloor n/2\rfloor`$. Every feasible block obeys $`p\gt[\binom{2h}{h}/4^h]^2`$ for $`0\lt p\lt1`$. In the weak-drive limit,

```math
\frac{2}{\pi}\leq\liminf_{p\downarrow0}p\,n_{\min}(p)
\leq\limsup_{p\downarrow0}p\,n_{\min}(p)\leq\frac{9}{8}.
```

Every $`0\lt p\leq1/128`$ admits an explicit receiver at $`n=2\lceil1/p\rceil`$. The [spectral and bond mixture](hybrid_receiver.md) admits an even block size asymptotic to $`9/(8p)`$ for sufficiently small $p$. The [bond receiver alone](asymptotics.md) gives the coefficient $`\pi/2`$. These receivers have nonzero-report probability $`O(\sqrt p)`$ uniformly in the input. The product of top eigenstates of $D$ has exact mean $`\sqrt p`$, so some input forces a nonzero-report probability at least $`\sqrt p`$.

At zero drive the device outputs zero using one copy. At $`p=1`$, measuring $Z$ on one copy with labels $+1$ and $-1$ is exact. For $`0\lt p\lt 1`$ a two-copy receiver is possible precisely for $`1/3\leq p\leq2/3`$. The [finite optimization](spin_program.md) gives this characterization.

## Subcritical coherence

Consider the exact linear score $`p\mathrm{Tr}(Z\rho)-c\mathrm{Tr}(X\rho)`$ on all inputs, subject to exact TPM calibration. For $`n\geq2`$ and small $p$, the largest fraction $`c/s\in[0,1]`$ scales as $`\Theta(\min\{\sqrt{np},1\})`$. The [converse](converse.md) bounds every candidate linear score. The [quadratic receiver](receivers.md#quadratic-receiver) attains the order. The sharp coefficient for full recovery remains open.
