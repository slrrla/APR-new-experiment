import unittest
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

class TestFixed(unittest.TestCase):
    def test_correct_addition(self):
        """Fixed: 3-qubit circuit correctly computes 1+1=2 (binary '10')."""
        qreg_q = QuantumRegister(3, 'q')
        creg_c = ClassicalRegister(2, 'c')
        circuit = QuantumCircuit(qreg_q, creg_c)

        circuit.x(qreg_q[0])  # A = 1
        circuit.x(qreg_q[1])  # B = 1
        circuit.ccx(qreg_q[0], qreg_q[1], qreg_q[2])  # Carry
        circuit.cx(qreg_q[0], qreg_q[1])                # Sum

        circuit.measure(qreg_q[1], creg_c[0])  # Sum bit
        circuit.measure(qreg_q[2], creg_c[1])  # Carry bit

        backend = AerSimulator()
        result = backend.run(circuit, shots=1024).result()
        counts = result.get_counts()

        # 1+1 = 2 → binary '10' → all 1024 shots should give '10'
        self.assertIn('10', counts)
        self.assertEqual(counts.get('10', 0), 1024)

if __name__ == '__main__':
    unittest.main(argv=[''])
