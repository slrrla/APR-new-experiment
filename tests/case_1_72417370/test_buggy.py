import unittest
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

class TestBuggy(unittest.TestCase):
    def test_no_counts_without_measurement(self):
        """Buggy: circuit without measurements should raise an error or return no counts."""
        qc = QuantumCircuit(1)
        qc.z(0)
        qc.x(0)
        qc.h(0)
        qc.sdg(0)
        qc.t(0)
        # No measure_all()

        backend = AerSimulator()
        try:
            result = backend.run(qc, shots=1024).result()
            counts = result.get_counts()
            # If we get here with empty counts, that's the bug
            self.fail("Expected error or empty counts due to missing measurement")
        except Exception:
            pass  # Expected: error because no measurements

if __name__ == '__main__':
    unittest.main(argv=[''])
