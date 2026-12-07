# Reproducing the finite checks

Run the commands below from the repository root using Python 3.10 or later. The learning and signed-readout scripts require NumPy. The exact calibration script uses only the Python standard library.

```bash
python -m pip install numpy
python verification/verify_learning.py
python verification/verify_signed_readout.py
python verification/verify_calibration.py
```

## What each calculation checks

| Calculation | Inputs and independent calculation | Expected outcome |
| --- | --- | --- |
| [Paired learning](verify_learning.py) | Builds all one- and two-qubit Pauli matrices and Bell states directly at visibilities 0, 0.6 and 1. Separately draws binary symplectic maps and solves the training system for one through eight qubits. | The probability errors are below numerical tolerance. With seed 20261207, eight qubits use 275 and 274 pairs. Both orders are recovered for all 300 sampled test directions. [Reference JSON](results/learning.json) |
| [Signed readout](verify_signed_readout.py) | Uses the physical one-qubit Hadamard and phase gates, all choices of their two Pauli frames, all input axes, and words of lengths two through four. Compares calibrated output signs with direct unitary conjugation. | All 2,688 tests pass using four single-gate calibrations. [Reference output](results/signed-readout.txt) |
| [Exact calibration](verify_calibration.py) | Enumerates the binary subspaces and symplectic products at one and two qubits. Compares optimized spans with the invariant-subspace formula at every calibration budget. Independently solves the one-qubit adaptive decision tree. | All 6 one-qubit and 720 two-qubit products pass. The one-qubit example gives 1/2, 1/2, 7/12, 2/3 and 1 for budgets 0 to 4. [Reference output](results/calibration.txt) |

The sampled training routine stops when it has full rank. Random input prompts can repeat. The density-matrix comparison explicitly includes Pauli strings with an odd number of Y factors, where transposition reverses the sign. Floating-point residuals can differ slightly across numerical libraries.

These calculations check finite matrix identities and sample instances under ideal operations. The analytical arguments provide the asymptotic sample lower bounds, arbitrary-size learning guarantee and minimax calibration costs. [Axis learning](../science/axis-learning.md) · [Memory and sample complexity](../science/memory-sample-tradeoff.md) · [Two-order calibration](../science/order-calibration.md)
