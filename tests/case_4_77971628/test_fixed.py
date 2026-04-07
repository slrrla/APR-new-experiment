import unittest
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

class TestFixed(unittest.TestCase):
    def test_prepare_state_inverse_works(self):
        """Fixed: prepare_state() + inverse() should succeed without error."""
        desired_vector = [0, 0.5, 0, 0.5, 0, 0.5, 0, 0.5]
        np_vector = np.array(desired_vector)
        state = Statevector(np_vector)

        qc = QuantumCircuit(3)
        qc.prepare_state(state, [0, 1, 2])

        backend = AerSimulator()
        qc_transpiled = transpile(qc, backend)

        try:
            inverse_qc = qc_transpiled.inverse()
        except Exception as e:
            self.fail(f"prepare_state + inverse should not raise: {e}")

        self.assertIsNotNone(inverse_qc)
        self.assertTrue(inverse_qc.num_qubits == 3)

if __name__ == '__main__':
    unittest.main(argv=[''])
