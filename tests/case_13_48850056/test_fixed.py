import unittest
from qiskit import QuantumCircuit
import math

class TestFixed(unittest.TestCase):
    def test_u_gate_exists(self):
        qc = QuantumCircuit(1)
        qc.u(math.pi, 0, 0, 0)
        qc.measure_all()

        self.assertEqual(qc.num_qubits, 1)

if __name__ == "__main__":
    unittest.main(argv=[''])
