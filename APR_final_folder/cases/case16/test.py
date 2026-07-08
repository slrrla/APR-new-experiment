# intent: 5-qubit GHZ statevector should be (|00000>+|11111>)/sqrt(2), not collapsed by measurement
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
import numpy as np
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_16.py"))

def _statevector(path):
    ns = runpy.run_path(path)
    result = None
    for v in ns.values():
        if hasattr(v, "get_statevector"):
            result = v
            break
    assert result is not None, "no result object produced by the script"
    return np.asarray(result.get_statevector(0), dtype=complex)

class Test(unittest.TestCase):
    def test_intent(self):
        sv = _statevector(MUT)
        self.assertEqual(sv.shape[0], 32)
        probs = np.abs(sv) ** 2
        # INTENT: GHZ -> only '00000' (index 0) and '11111' (index 31), each prob 0.5
        for idx in range(32):
            if idx in (0, 31):
                self.assertAlmostEqual(probs[idx], 0.5, places=6)
            else:
                self.assertAlmostEqual(probs[idx], 0.0, places=6)

if __name__ == '__main__':
    unittest.main(argv=[''])
