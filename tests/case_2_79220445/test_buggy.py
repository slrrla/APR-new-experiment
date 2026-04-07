import unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

class TestBuggy(unittest.TestCase):
    def test_wrong_qubit_order(self):
        """Buggy: without reverse_bits, state does not match expected |011> - |100>."""
        qc = QuantumCircuit(3)
        qc.h(0)
        qc.x(1)
        qc.cx(0, 1)
        qc.cx(1, 2)
        qc.z(0)

        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()

        # User expects non-zero amplitudes at |011> and |100>
        # But due to Qiskit ordering, these appear at different positions
        expected_states = {'011', '100'}
        actual_states = set(probs.keys())

        # The bug: the states with non-zero probability don't match expectation
        self.assertFalse(
            expected_states == actual_states,
            "Without reverse_bits, states should NOT match textbook ordering"
        )

if __name__ == '__main__':
    unittest.main(argv=[''])
