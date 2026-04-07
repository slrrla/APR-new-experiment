import unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

class TestFixed(unittest.TestCase):
    def test_statevector_from_circuit(self):
        """Fixed: Statevector from QuantumCircuit correctly represents |00>."""
        qc = QuantumCircuit(2)
        ket = Statevector(qc)

        # Verify it's the |00> state
        expected = np.array([1, 0, 0, 0], dtype=complex)
        np.testing.assert_array_almost_equal(ket.data, expected)
        self.assertEqual(ket.num_qubits, 2)

        # Verify probabilities: 100% chance of |00>
        probs = ket.probabilities_dict()
        self.assertAlmostEqual(probs.get('00', 0), 1.0)

if __name__ == '__main__':
    unittest.main(argv=[''])
