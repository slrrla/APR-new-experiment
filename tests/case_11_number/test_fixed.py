import unittest
from qiskit_aer import Aer
from qiskit import QuantumCircuit

class TestFixed(unittest.TestCase):
    def test_aer_import_works(self):
        qc = QuantumCircuit(1)
        qc.h(0)
        qc.measure_all()

        backend = Aer.get_backend('qasm_simulator')
        result = backend.run(qc, shots=1024).result()
        counts = result.get_counts()

        self.assertIsInstance(counts, dict)
        self.assertTrue(len(counts) > 0)

if __name__ == "__main__":
    unittest.main(argv=[''])
