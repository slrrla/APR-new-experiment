import unittest
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

class TestBuggy(unittest.TestCase):
    def test_missing_final_measurement(self):
        """Buggy: q2 measurement added after execution, result only has 2 bits."""
        qc = QuantumCircuit(3, 3)
        qc.x(0)
        qc.barrier()
        qc.h(1)
        qc.cx(1, 2)
        qc.barrier()
        qc.cx(0, 1)
        qc.h(0)
        qc.barrier()
        qc.measure(0, 0)
        qc.measure(1, 1)
        qc.cx(1, 2)
        qc.cz(0, 2)
        # q2 not measured before execution

        backend = AerSimulator()
        result = backend.run(qc, shots=100).result()
        counts = result.get_counts()

        # Without measuring q2, the third classical bit is always 0
        for bitstring in counts.keys():
            # bitstring format: c2 c1 c0 - c2 should always be 0
            self.assertEqual(bitstring[0], '0',
                "Without q2 measurement, c2 should always be 0")

if __name__ == '__main__':
    unittest.main(argv=[''])
