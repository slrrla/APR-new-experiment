import unittest
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

class TestFixed(unittest.TestCase):
    def test_transpile_required(self):
        qc = QuantumCircuit(2)
        qc.h(0)

        backend = Aer.get_backend('qasm_simulator')
        tqc = transpile(qc, backend)

        self.assertIsNotNone(tqc)

if __name__ == "__main__":
    unittest.main(argv=[''])
