import unittest
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

class TestFixed(unittest.TestCase):
    def test_teleportation_complete(self):
        """Fixed: q2 measured before execution, teleported state |1> appears."""
        qc = QuantumCircuit(3, 3)
        qc.x(0)       # Teleport |1>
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
        qc.measure(2, 2)  # Measure teleported qubit

        backend = AerSimulator()
        result = backend.run(qc, shots=100).result()
        counts = result.get_counts()

        # q2 should always be |1> (teleported from q0)
        # bitstring format: c2 c1 c0 → c2 should always be 1
        for bitstring in counts.keys():
            self.assertEqual(bitstring[0], '1',
                f"Teleported qubit should be 1, got bitstring {bitstring}")

if __name__ == '__main__':
    unittest.main(argv=[''])
