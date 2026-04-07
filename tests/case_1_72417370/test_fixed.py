import unittest
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

class TestFixed(unittest.TestCase):
    def test_counts_with_measurement(self):
        """Fixed: circuit with measure_all() should return valid counts."""
        qc = QuantumCircuit(1)
        qc.z(0)
        qc.x(0)
        qc.h(0)
        qc.sdg(0)
        qc.t(0)
        qc.measure_all()

        backend = AerSimulator()
        result = backend.run(qc, shots=1024).result()
        counts = result.get_counts()
        self.assertIsInstance(counts, dict)
        self.assertTrue(len(counts) > 0, "Counts should not be empty")
        total = sum(counts.values())
        self.assertEqual(total, 1024, "Total shots should equal 1024")

if __name__ == '__main__':
    unittest.main(argv=[''])
