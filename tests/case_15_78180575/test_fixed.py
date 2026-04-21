import unittest
from qiskit_aer import Aer
from qiskit import QuantumCircuit

class TestFixed(unittest.TestCase):
    def test_aer_fixed(self):
        qc = QuantumCircuit(1)
        qc.x(0)
        qc.measure_all()

        backend = Aer.get_backend('qasm_simulator')
        result = backend.run(qc, shots=1024).result()

        self.assertEqual(sum(result.get_counts().values()), 1024)

if __name__ == "__main__":
    unittest.main(argv=[''])
