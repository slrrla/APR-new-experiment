# intent: binding parameters must bind global_phase in custom gate definitions; assign x=pi to a 1-qubit circuit with global_phase=x yields Operator [[-1]]
# bug_type: CRASH
import os, runpy, unittest
import numpy as np
from qiskit.quantum_info import Operator

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_version.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        # buggy version raises TypeError during run_path -> bug detected
        ns = runpy.run_path(MUT)
        ops = [v for v in ns.values() if isinstance(v, Operator)]
        self.assertTrue(ops, "no Operator produced by the script")
        op = ops[-1]
        # global_phase=pi on a single qubit identity -> multiply by exp(i*pi) = -1
        expected = np.array([[-1.0 + 0j, 0.0 + 0j],
                             [0.0 + 0j, -1.0 + 0j]])
        self.assertTrue(np.allclose(op.data, expected, atol=1e-9),
                        msg=f"unexpected operator: {op.data}")

if __name__ == '__main__':
    unittest.main(argv=[''])
