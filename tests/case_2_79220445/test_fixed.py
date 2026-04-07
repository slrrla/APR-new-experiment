import unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

class TestFixed(unittest.TestCase):
    def test_correct_qubit_order(self):
        """Fixed: with reverse_bits, state matches expected |011> and |100>."""
        qc = QuantumCircuit(3)
        qc.h(0)
        qc.x(1)
        qc.cx(0, 1)
        qc.cx(1, 2)
        qc.z(0)

        qc_reversed = qc.reverse_bits()
        sv = Statevector.from_instruction(qc_reversed)
        probs = sv.probabilities_dict()

        expected_states = {'011', '100'}
        actual_states = {k for k, v in probs.items() if v > 0.01}

        self.assertEqual(
            expected_states, actual_states,
            f"Expected states {expected_states}, got {actual_states}"
        )

if __name__ == '__main__':
    unittest.main(argv=[''])
