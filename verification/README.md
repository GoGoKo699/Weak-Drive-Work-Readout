# Reproduce the finite checks

From the repository root use Python 3.10 or later, with assertions enabled. Both scripts use only the standard library.

```bash
python3 verification/verify.py
```

A successful run exits with status zero. It checks the exact fair-sign formula through 64 copies, the two-copy interval, the quadratic receiver and representative spin-bond layers, then runs the joint measurement checks. To run only the latter, use `python3 verification/joint.py`.

## Four effects in every spin

[The joint script](joint.py) builds the four final matrices for every spin and checks every energy layer for these drives.

| Flip probability | Copies | Spin blocks | Feature |
|---|---:|---:|---|
| 1/2 | 48 | 25 | Half mixing and the largest allowed aligned probability |
| 3/8 | 64 | 33 | Both initial and final labels |
| 1/4 | 96 | 49 | Outside the exact two-copy window |
| 3/4 | 96 | 49 | Final labels exchanged and restored |

The counts exercise the explicit sufficient bound. In particular, two copies already suffice in the first two rows.

The low-spin calculation builds the spectral projections by tensor rotation. The high-spin calculation splits each Dicke vector into two halves, rotates the second half and compresses the effects for all common-threshold outcomes. The program checks the exact integer multiplicities and ladder traces, computes the layer correction, and tests the corrected matrices. It compares the two marginals entry by entry with the collective spin operators, checks the sum against identity and verifies all four TPM probabilities in each layer. The expected output includes a `Joint receiver` line for each row with maximum absolute entry errors below `1e-10`.

The symmetry and positive-semidefiniteness checks use the same tolerance. The latter uses Cholesky after adding `1e-10` times the identity, to allow for roundoff at singular effects. These are numerical diagnostics. The [analytical proof](../science/joint_receiver.md) establishes positivity and calibration for the full range.

To exercise a smaller flip probability with 97 spin blocks, run the longer check separately.

```bash
python3 - <<'PY'
from runpy import run_path
check_pair = run_path("verification/joint.py")["check_pair"]
check_pair(192, 0.125)
PY
```

The [spin-block program](../science/spin_program.md) gives an exact feasibility formulation for other copy counts. These checks do not optimize the asymptotic coefficient or simulate finite-precision gate synthesis.
