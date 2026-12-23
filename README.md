# Weak-Drive Work Readout

**Can a measurement report both the initial and final energy of a driven qubit while preserving the statistics each measurement would give on its own?**

Yes. For any known qubit drive, a collective measurement on identical preparations of an unknown state returns one pair of energy labels. Each marginal is exact, even on coherent inputs. On every energy-diagonal input the full joint distribution agrees with the standard two-point measurement (TPM). These are statistical guarantees for one system. All copies are consumed.

**Keeping both energy labels has no extra leading copy cost as the drive weakens.** For a cyclic drive of flip probability $`p`$, let $`n_{\min}`$ and $`n_{\mathrm{pair}}`$ denote the minimum copy counts for reporting the work value and the energy pair, respectively. Their ratio tends to one. More precisely,

```math
\begin{aligned}
p\,n_{\min}(p)&\longrightarrow C_*,\\
p\,n_{\mathrm{pair}}(p)&\longrightarrow C_*,\\
2/\pi\le C_*&\le1 .
\end{aligned}
```

The [common limit](science/common_limit.md) is determined by trace norms of tridiagonal matrices. Diagonal input states give the lower bound for work alone. A measurement built from the same matrices reaches that bound for the full pair, with a [separate correction near full polarization](science/polar_receiver.md). Both tasks require exact two-point calibration on every energy-diagonal input. Work alone also requires the exact mean on every input. A closed form for the coefficient remains open.

The following finite guarantees are useful when the drive strength is specified or the frequency of changes must also vanish.

| Task | Guarantee |
|---|---|
| Initial and final labels | For $`q=\min(p,1-p)\gt0`$, any even $`n\ge24/q`$ suffices. Near a swap the same leading coefficient applies with $`q`$ in place of $`p`$. One copy suffices at either commuting endpoint. |
| Cyclic work values −1, 0, +1 | For $`0\lt p\le1/128`$, $`2\lceil1/p\rceil`$ copies suffice. |
| Frequency of nonzero work | These finite constructions give a uniform $`O(\sqrt p)`$ probability as $`p\downarrow0`$. Some input forces at least $`\sqrt p`$ for any exact receiver. The construction for the common limit can report changes half the time on coherent inputs. |

The [finite four-outcome construction](science/joint_receiver.md) uses the total spin of the copies. At high spin it couples two measured energy fractions using the same random threshold. At low spin it uses the positive and negative parts of the difference between the two one-bit effects. A correction within each energy layer recovers the TPM correlations while leaving both marginals intact.

For $`0\lt p\lt1`$, two copies suffice precisely when $`1/3\le p\le2/3`$. For weaker drives the number of copies can grow with the known drive strength. The [fixed-budget obstruction and the two-copy result](references/RELATED_WORK.md) explain why that dependence matters.

## Read the result

| Question | Account |
|---|---|
| What must the measurement reproduce? | [Model and theorems](science/model.md) |
| Why do the two copy counts agree at leading order? | [Common coefficient and proof](science/common_limit.md) and [polar measurement](science/polar_receiver.md) |
| How are both energy records obtained? | [Joint receiver and proof](science/joint_receiver.md) |
| Why does a weak drive force many copies? | [Copy lower bound](science/converse.md) |
| How do the three-outcome measurements work? | [Receivers](science/receivers.md) and [vanishing-report construction](science/hybrid_receiver.md) |
| Why can splitting the zero-work label fail? | [Spin-block optimization](science/spin_program.md) |
| How does this relate to prior work? | [Prior work](references/RELATED_WORK.md) |

## Learn and reproduce

Start with the [Watrous bridge](learning/WATROUS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) maps questions to proof locations. Run the [finite checks](verification/README.md) with Python 3.10 or later.

```bash
python3 verification/verify.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
