# Reproduce the finite checks

From the repository root, run the standard-library verifier with Python 3.10 or later.

```bash
python3 verification/verify.py
```

The script checks the finite fair-sign formula, the two-copy condition, the quadratic receiver identities and normalization, and representative spin-bond excitation layers. The analytical proofs cover the continuous range of drive parameters. The [spin-block program](../science/spin_program.md) specifies how to test other copy counts and the extra two-energy marginal constraints.
