# Weak-Drive Work Readout

**Can a measurement report both the initial and final energy of a driven qubit while preserving the statistics each measurement would give on its own?**

Yes. For any known qubit drive, a collective measurement on identical preparations of an unknown state returns one pair of energy labels. Each marginal is exact, even on coherent inputs. On every energy-diagonal input the full joint distribution agrees with the standard two-point measurement (TPM). These are statistical guarantees for one system. All copies are consumed.

For a weak drive with flip probability $`p`$, recording both labels takes **$`\Theta(1/p)`$ copies** as $`p`$ tends to zero. For a cyclic drive, reporting only the work difference takes the same order. The two tasks have different known upper bounds.

| Task | Guarantee |
|---|---|
| Initial and final labels | For $`q=\min(p,1-p)\gt0`$, any even $`n\ge24/q`$ suffices. The optimal count is $`\Theta(1/q)`$ as $`q\downarrow0`$. One copy suffices at either endpoint. |
| Work values −1, 0, +1 for a cyclic drive | Exact TPM on diagonal states and exact mean energy change on all states. For $`0\lt p\le1/128`$, $`2\lceil1/p\rceil`$ copies suffice. The optimal count times $`p`$ has liminf at least $`2/\pi`$ and limsup at most $`9/8`$ as $`p\downarrow0`$. |
| Frequency of nonzero work for a cyclic drive | Both weak-drive constructions achieve a uniform $`O(\sqrt p)`$ probability. Some input forces at least $`\sqrt p`$ for any exact receiver. |

The [four-outcome construction](science/joint_receiver.md) uses the total spin of the copies. At high spin it couples two measured energy fractions using the same random threshold. At low spin it uses the positive and negative parts of the difference between the two one-bit effects. A correction within each energy layer recovers the TPM correlations while leaving both marginals intact.

For $`0\lt p\lt1`$, two copies suffice precisely when $`1/3\le p\le2/3`$. For weaker drives the number of copies can grow with the known drive strength. The [fixed-budget obstruction and the two-copy result](references/RELATED_WORK.md) explain why that dependence matters. The optimal weak-drive coefficient for each task remains open.

## Read the result

| Question | Account |
|---|---|
| What must the measurement reproduce? | [Model and theorems](science/model.md) |
| How are both energy records obtained? | [Joint receiver and proof](science/joint_receiver.md) |
| Why does a weak drive force many copies? | [Copy lower bound](science/converse.md) |
| How do the three-outcome measurements work? | [Receivers](science/receivers.md) and [asymptotic coefficient](science/hybrid_receiver.md) |
| Why can splitting the zero-work label fail? | [Spin-block optimization](science/spin_program.md) |
| How does this relate to prior work? | [Prior work](references/RELATED_WORK.md) |

## Learn and reproduce

Start with the [Watrous bridge](learning/WATROUS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) maps questions to proof locations. Run the [finite checks](verification/README.md) with Python 3.10 or later.

```bash
python3 verification/verify.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
