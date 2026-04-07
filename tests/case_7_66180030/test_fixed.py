import unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

class TestFixed(unittest.TestCase):
    def test_phase_equivalence_detected(self):
        """Fixed: equiv() correctly detects states are equivalent up to phase."""
        circ1 = QuantumCircuit(1)

        circ2 = QuantumCircuit(1)
        circ2.x(0)
        circ2.h(0)
        circ2.x(0)
        circ2.h(0)
        circ2.x(0)

        sv1 = Statevector.from_instruction(circ1)
        sv2 = Statevector.from_instruction(circ2)

        # Not identical element-wise
        self.assertFalse(np.allclose(sv1.data, sv2.data))
        # But equivalent up to global phase
        self.assertTrue(sv1.equiv(sv2),
            "States should be equivalent up to global phase")

if __name__ == '__main__':
    unittest.main(argv=[''])
