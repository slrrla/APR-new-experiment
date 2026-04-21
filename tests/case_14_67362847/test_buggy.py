import unittest

class TestBuggy(unittest.TestCase):
    def test_missing_transpile(self):
        from qiskit import QuantumCircuit
        qc = QuantumCircuit(2)
        self.assertEqual(qc.num_qubits, 2)

if __name__ == "__main__":
    unittest.main(argv=[''])
