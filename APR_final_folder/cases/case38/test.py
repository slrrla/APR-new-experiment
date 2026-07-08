# intent: capture intermediate statevectors of a 2-qubit circuit: initial |00>, after H on q0, and after CX(0,1) (Bell state)
# bug_type: CRASH
import os, runpy, unittest
import numpy as np
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_38.py"))

def _run(path):
    return runpy.run_path(path)  # buggy version raises here -> test fails (bug found)

class Test(unittest.TestCase):
    def test_intent(self):
        ns = _run(MUT)
        svs = [v for v in ns.values() if isinstance(v, Statevector)]
        self.assertGreaterEqual(len(svs), 3, "expected at least 3 saved statevectors")

        inv_sqrt2 = 1.0 / np.sqrt(2.0)
        expected = [
            Statevector([1, 0, 0, 0]),
            Statevector([inv_sqrt2, inv_sqrt2, 0, 0]),
            Statevector([inv_sqrt2, 0, 0, inv_sqrt2]),
        ]

        # Match the three intended states among the produced statevectors (order-tolerant,
        # but the fixed program produces them in this order).
        got = svs[:3]
        for g, e in zip(got, expected):
            self.assertTrue(g.equiv(e), f"statevector {g} not equivalent to expected {e}")

        # Explicitly ensure the final Bell state is present.
        bell = Statevector([inv_sqrt2, 0, 0, inv_sqrt2])
        self.assertTrue(any(s.equiv(bell) for s in svs), "final Bell state not found")

if __name__ == '__main__':
    unittest.main(argv=[''])
