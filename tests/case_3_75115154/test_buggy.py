import unittest
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

class TestBuggy(unittest.TestCase):
    def test_wrong_addition(self):
        """Buggy: 2-qubit circuit cannot correctly compute 1+1=2."""
        qreg_q = QuantumRegister(2, 'q')
        creg_c = ClassicalRegister(2, 'c')
        circuit = QuantumCircuit(qreg_q, creg_c)

        circuit.x(qreg_q[0])
        circuit.measure(qreg_q[0], creg_c[0])
        circuit.measure(qreg_q[1], creg_c[0])
        circuit.x(qreg_q[1])

        backend = AerSimulator()
        result = backend.run(circuit, shots=1024).result()
        counts = result.get_counts()

        # 1+1 should give '10' (binary for 2), but buggy circuit cannot produce this
        self.assertNotIn('10', counts,
            "Buggy circuit should NOT correctly compute 1+1=2")

if __name__ == '__main__':
    unittest.main(argv=[''])
