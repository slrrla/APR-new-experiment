import unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

class TestBuggy(unittest.TestCase):
    def test_phase_difference_not_detected(self):
        """Buggy: direct comparison shows states are different."""
        circ1 = QuantumCircuit(1)

        circ2 = QuantumCircuit(1)
        circ2.x(0)
        circ2.h(0)
        circ2.x(0)
        circ2.h(0)
        circ2.x(0)

        sv1 = Statevector.from_instruction(circ1)
        sv2 = Statevector.from_instruction(circ2)

        # The states are NOT element-wise equal (global phase of pi)
        self.assertFalse(np.allclose(sv1.data, sv2.data),
            "States should NOT be identical due to global phase")

if __name__ == '__main__':
    unittest.main(argv=[''])
