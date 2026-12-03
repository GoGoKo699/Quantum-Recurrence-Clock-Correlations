# Verification

From the repository root, use Python 3.10 or later with NumPy and SymPy.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_recurrence.py
python3 verification/verify_detector_and_cost.py
```

The recurrence verifier checks a stationary rank-two trace identity and a five-level transfer function with three spectral zeros. It compares the triangle's finite Markov map with the independent-jitter rate, the exact alternating cap, and the joint limit as both repeat probability and jitter decrease. It also expands the exact four-level determinant with SymPy and obtains a per-cycle quartic coefficient approaching 2.

Representative output includes a trace identity residual near machine precision, a triangle ratio approaching 9 when dividing the dark gap by repeat probability times squared jitter, and a quartic per-cycle coefficient near 1.9998 at jitter 0.00625. Finite precision affects very small eigenvalue differences.

The detector verifier compares the finite map against the report-error cap identity. It follows the noisy rare-repeat limit and extracts the first-click record distances for vanishing jitter and repeat probability. Both scripts use deterministic inputs or a fixed seed. The calculations check selected finite instances. The [proofs](../science/README.md) give the conditions and limiting statements.
