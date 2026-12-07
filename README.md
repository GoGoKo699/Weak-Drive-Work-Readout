# Weak-Drive Work Readout

How many copies make it possible to report an ordinary work outcome for a weak qubit drive while preserving the classical work distribution and the exact coherent mean?

For a known cyclic drive with flip probability $p$, the answer is **$`\Theta(p^{-1})`$ copies** as $p$ tends to zero. The receiver returns one of $-1$, $0$, and $+1$. On energy-diagonal inputs it exactly matches the two-point measurement (TPM) distribution. On every input its mean equals the unmeasured energy change.

| Result | Guarantee |
|---|---|
| Necessary copy count | $`\liminf_{p\downarrow0}p\,n_{\min}(p)\geq 2/\pi`$. |
| Explicit receiver | $`n=2\lceil 1/p\rceil`$ copies suffice for $`0\lt p\leq 1/128`$. |
| Asymptotic sufficient count | $`\limsup_{p\downarrow0}p\,n_{\min}(p)\leq 9/8`$. |
| Vanishing reports | The probability of nonzero work is uniformly $`O(\sqrt p)`$ for the constructed receiver. Some input forces at least $`\sqrt p`$ for any exact receiver. |

The receiver interferes neighboring levels of collective spin and uses a diagonal correction to recover the TPM probabilities. The converse applies to every collective positive operator-valued measure. Each trial charges all copies and produces an outcome.

The 2017 no-go theorem rules out one finite copy budget for arbitrarily weak drives. Here the receiver knows the drive and its copy budget grows as the drive weakens. The two equal-energy transitions share the zero output. [Perarnau-Llobet et al., Appendix B.2](https://arxiv.org/pdf/1606.08368)

## Read the result

| Question | Account |
|---|---|
| What must the measurement reproduce? | [Model and theorems](science/model.md) |
| Why does a weak drive force many copies? | [Copy lower bound](science/converse.md) |
| How do the measurements work? | [Receivers](science/receivers.md) and [asymptotic coefficient](science/hybrid_receiver.md) |
| Can the two energy marginals be recovered too? | [Spin-block optimization](science/spin_program.md) |
| How does this relate to prior work? | [Prior work](references/RELATED_WORK.md) |

## Learn and reproduce

Use the [Watrous bridge and 30 milestones](learning/README.md) for the measurement and spin background. The [reading guide](llms.txt) maps specific questions to the relevant proofs. Run the [finite checks](verification/README.md) with Python 3.10 or later.

```bash
python3 verification/verify.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
