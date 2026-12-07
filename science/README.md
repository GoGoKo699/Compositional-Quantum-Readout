# Paired training for a composed measurement

An unknown Clifford gate moves a Pauli observable to a new measurement direction and may reverse its sign. Given a second unknown gate, the target is to read a bit **after the first joint use of the two gates**. Each training example has passed through just one gate. The receiver learns a classical rule for measuring a fresh quantum register.

## Physical access and scoring

1. Fix two $`n`$-qubit Clifford gates. A public label declares the single gate used and a nonidentity input Pauli. The source chooses a private fair sign and independently prepares two mixed eigenstates conditional on that same sign. Each register passes through the declared gate. A pair costs two preparations and two gate uses.
2. Between the arrivals in a pair the learner can keep at most $`k`$ qubits and arbitrary classical records. It measures its remaining quantum systems at the end of each pair. A learner with $`k=0`$ can choose any whole-register measurement and use earlier outcomes when choosing later measurements.
3. A signed calibration instead supplies one noiseless register from a known positive input eigenspace and one specified gate. The learner can choose the setting. The register is the only information supplied about the result.
4. At test the source chooses a fresh fair bit, uniform nonzero input direction, and an announced order. A single register arrives after the two gates. Every prepared test contributes to the success rate. The output sign relative to a canonical Pauli and the original input sign are two different scores. Decoding the latter also needs the action of the gates on signs.

The source can prepare a mixed Pauli eigenspace by drawing local eigenstates subject to the chosen parity and taking the maximally mixed state on identity factors. It repeats that preparation privately for the second copy. Independent draws of the **sign** for the two copies would erase their useful correlation. The learner receives output registers and classical settings. It has no coherent access to the source or its gates.

| Result | Conditions | Reading |
| --- | --- | --- |
| Efficiently learn both unsigned actions with $`O(n^2+\log(1/\delta))`$ pairs | Full contrast, $`k=n`$, confidence $`1-\delta`$ | [Bell measurements and reconstruction](axis-learning.md) |
| Tight $`\Theta_\gamma(n^2 2^{n-k}/\eta^4)`$ pair cost for a fixed advantage on a canonical output sign | Training contrast $`\eta`$, uniform test directions, pair settings independent of earlier pair outcomes | [Memory and sample complexity](memory-sample-tradeoff.md) |
| Recover the original bit with $`4n`$ signed calibrations after axis learning | Full contrast, either order and every test direction | [Calibration and the early-readout lower bound](signed-composition.md) |
| Determine the exact best success for a partial calibration | Unsigned actions supplied, noiseless calibrations before the test direction is announced | [Single-order and two-order calibration](order-calibration.md) |

## Physical scope

The advantage counts copies of quantum training data. The learned symplectic matrices, sign records and subsequent matrix products are classical. Test observables are Pauli strings measurable by local measurements and a classical parity. The efficient ideal decoder uses exact parity constraints. At lower visibility the sample bound survives with an exhaustive decoder, whose running time can be exponential. Independent local noise on many qubits can reduce the effective visibility as the register grows. A hardware experiment would need to specify that noise and the storage time.

The pair-memory theorem counts the quantum memory retained between the two arrivals and resets that memory after each example. Shared classical records are unrestricted. Coherent memory retained across *different* examples defines another resource model for $`k\gt 0`$. The sample comparison concerns learning from quantum preparations. The wide gap in these sample counts is compatible with efficient classical conjugation once the matrices are known.

[Related literature](../references/README.md) · [Reproducing the finite checks](../verification/README.md)
