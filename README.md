# Compositional Quantum Readout

A sender hides a bit in the sign of a Pauli measurement and passes the register through two unknown Clifford gates. The receiver learns from examples of each gate separately. When the gates are used together for the first time, can the receiver choose the right measurement and recover the sender’s bit?

On one qubit, the Hadamard gate followed by the phase gate sends $`X`$ to $`Z`$. Reversing their order sends $`X`$ to $`-Y`$. The receiver must choose a different detector and reverse the meaning of its two outcomes. On many qubits, the cost of learning to make those choices depends on when the training specimens are measured.

## What quantum memory buys

- **Learning from pairs.** Each example supplies two physical registers prepared independently with the same hidden sign, the same input direction and the same single gate. At ideal visibility, a receiver that keeps the first register until the second arrives can learn both gates’ unsigned actions in polynomial time using $`O(n^2+\log(1/\delta))`$ pairs. A further $`4n`$ noiseless examples with known input signs suffice to recover the sender’s bit after either order, with training confidence at least $`1-\delta`$. [Learning the axes](science/axis-learning.md) · [Recovering signs](science/signed-composition.md)
- **The cost of measuring immediately.** A receiver that measures every register before the next arrives needs $`\Omega(2^n)`$ training rounds to beat guessing by a fixed amount on a fresh test. It can adapt its measurements and choose between paired and known-sign examples. Each receiver gets the same kind of test specimen. [Sample lower bound](science/signed-composition.md)
- **The price of leaving both orders open.** Once the unsigned actions are known, a precise algebraic condition determines whether the same calibrations work equally well in both orders. With two single-gate calibrations, the one-qubit example above gives success $`2/3`$ for a fixed order and $`7/12`$ for a fair choice between orders. A third calibration restores $`2/3`$. [Proof and general criterion](science/order-calibration.md)

What the receiver learns is classical. Binary matrix multiplication composes the learned actions, and a signed Pauli measurement reads the fresh quantum register. The exponential separation concerns the number of physical training examples. At reduced visibility the sample bound for nonadaptive recovery still holds in the specified noise model, while the decoder supplied here can take exponential time. [Memory and sample complexity](science/memory-sample-tradeoff.md)

## Reading and reproducing the result

| To explore | Start here |
| --- | --- |
| The experiment, resource model and proof sequence | [Scientific overview](science/README.md) |
| A worked example using familiar gates | [From Gottesman’s Heisenberg representation to the readout experiment](learning/bridge.md) |
| A guided path from Pauli measurements to the order criterion | [Thirty learning milestones](learning/milestones.md) |
| The closest Bell-sampling, memory and process-learning results | [References and attribution](references/README.md) |
| Exact small systems and seeded learning trials | [Verification commands and expected results](verification/README.md) |
| A question-to-file index | [Reader guide](llms.txt) |

Run the exact calibration check from the repository root with `python3 verification/verify_calibration.py`. The verification guide also covers density-matrix checks, ideal learning through eight qubits and direct simulation of the sender’s bit.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
