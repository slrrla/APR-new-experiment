import unittest
from qiskit.quantum_info import Statevector

class TestBuggy(unittest.TestCase):
    def test_raw_statevector_no_circuit(self):
        """Buggy: Statevector from raw array has no circuit association."""
        ket = Statevector([1.+0.j, 0.+0.j, 0.+0.j, 0.+0.j])

        # The statevector exists but wasn't derived from a circuit
        # It cannot be meaningfully extended or composed with circuits
        self.assertEqual(ket.num_qubits, 2)
        # The issue: user wanted to use this with a circuit but created it standalone

if __name__ == '__main__':
    unittest.main(argv=[''])
