import unittest
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

class TestFixed(unittest.TestCase):
    def test_transpile_runs(self):
        qc = QuantumCircuit(1)
        qc.h(0)
        qc.measure_all()

        backend = Aer.get_backend('qasm_simulator')
        tqc = transpile(qc, backend)
        result = backend.run(tqc, shots=1024).result()

        self.assertEqual(sum(result.get_counts().values()), 1024)

if __name__ == "__main__":
    unittest.main(argv=[''])
