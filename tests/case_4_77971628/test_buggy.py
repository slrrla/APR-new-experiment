import unittest
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

class TestBuggy(unittest.TestCase):
    def test_initialize_inverse_fails(self):
        """Buggy: initialize() + inverse() should raise an error."""
        desired_vector = [0, 0.5, 0, 0.5, 0, 0.5, 0, 0.5]
        qc = QuantumCircuit(3)
        qc.initialize(desired_vector)

        backend = AerSimulator()
        qc_transpiled = transpile(qc, backend)

        with self.assertRaises(Exception):
            qc_transpiled.inverse()

if __name__ == '__main__':
    unittest.main(argv=[''])
