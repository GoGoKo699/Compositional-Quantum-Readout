"""Check composition and recovery of input signs with physical one-qubit gates."""
from itertools import product
import numpy as np

IDENTITY = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
Y = 1j * X @ Z
PAULIS = (IDENTITY, X, Z, Y)
HADAMARD = (X + Z) / np.sqrt(2)
PHASE = np.diag([1, 1j])
REFERENCE = (HADAMARD, PHASE)


def conjugate(gate, observable):
    return gate @ observable @ gate.conj().T


def identify(observable):
    coefficients = [np.trace(p @ observable).real / 2 for p in PAULIS]
    index = int(np.argmax(np.abs(coefficients)))
    assert np.isclose(abs(coefficients[index]), 1)
    return index, 1 if coefficients[index] > 0 else -1


def recover_table(gate, reference):
    # X and Z form a basis for binary output directions. The remaining
    # unknown signs form a character of the output Pauli label.
    frame_parities = {}
    for output in (1, 2):
        probe = conjugate(reference.conj().T, PAULIS[output])
        index, observed_sign = identify(conjugate(gate, probe))
        assert index == output
        frame_parities[output] = observed_sign
    table = {}
    for label in range(1, 4):
        index, sign = identify(conjugate(reference, PAULIS[label]))
        for basis_label in (1, 2):
            if index & basis_label:
                sign *= frame_parities[basis_label]
        table[label] = (index, sign)
    return table


def main():
    tests = 0
    for h_a, h_b in product(PAULIS, repeat=2):
        gates = (h_a @ HADAMARD, h_b @ PHASE)
        tables = [recover_table(g, r) for g, r in zip(gates, REFERENCE)]
        for length in range(2, 5):
            for word in product(range(2), repeat=length):
                unitary = IDENTITY
                for token in word:
                    unitary = gates[token] @ unitary
                for label in range(1, 4):
                    index, sign = label, 1
                    for token in word:
                        index, factor = tables[token][index]
                        sign *= factor
                    for bit in (-1, 1):
                        state = conjugate(unitary, (IDENTITY + bit * PAULIS[label]) / 2)
                        expected = np.trace(state @ (sign * PAULIS[index])).real
                        assert abs(expected - bit) < 1e-12
                        tests += 1
    print(f"All {tests} physical source-bit tests passed using four single-token calibrations.")


if __name__ == "__main__":
    main()

