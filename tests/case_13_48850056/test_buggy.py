import unittest

class TestBuggy(unittest.TestCase):
    def test_old_gate_style(self):
        from qiskit import QuantumCircuit
        qc = QuantumCircuit(1)
        self.assertTrue(hasattr(qc, "x"))

if __name__ == "__main__":
    unittest.main(argv=[''])
