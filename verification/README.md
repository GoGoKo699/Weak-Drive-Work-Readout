# Reproduce the finite checks

From the repository root use Python 3.10 or later, with assertions enabled. All scripts use only the standard library.

```bash
python3 verification/verify.py
```

A successful run exits with status zero. It checks the exact fair-sign formula through 64 copies, the two-copy interval, the quadratic receiver and representative spin-bond layers, then runs the finite joint measurement and common-limit checks. To run only the finite joint measurement checks, use `python3 verification/joint.py`.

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

## Checks for the common coefficient

Run `python3 verification/common.py` for the [common limit](../science/common_limit.md) alone. The [script](common.py) performs three tests.

* At four polarizations it compares a two-level weighted trace norm with the direct trace-and-determinant formula. For six levels the finite values approach the limiting matrix value at increasing copy counts. The test checks positivity after undoing the weights.
* At 100 copies and $`p=0.0064`$, it compresses the two one-site projectors by summing over the other 98 sites. It applies both polar subtractions and checks positivity, normalization, both marginals, the [one-excitation calculation](../learning/WATROUS_BRIDGE.md#the-price-of-keeping-the-two-zero-histories) and the change rate on a plus state. This is a test of the top spin.
* At 100 copies and $`p=0.008`$, it constructs the complete receiver in all 51 spins and checks every layer. The finite example uses four levels per end, spectral-to-interior interpolation from 0.25 to 0.50 and interior-to-polar interpolation from 0.90 to 0.95 in spin fraction. These choices test a wider transition region than the one used to prove asymptotic existence. The script verifies the shortfalls, final positivity, row and column sums, and all four calibrated probabilities directly.

The expected one-excitation minority probability is 0.00006186. The last line should report a maximum TPM residual below `1e-10`. The positive-matrix tests use the same shifted Cholesky tolerance as the finite joint receiver. These finite calculations leave the exact value of the variational infimum and the onset of the asymptotic guarantee to analysis.
