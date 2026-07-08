# intent: appending Operator(circ) with crz controls on qubit 0 should equal directly applying crz(control=qae[0]) gates
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info.operators import Operator

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_8.py"))

def _last_operator(path):
    ns = runpy.run_path(path)
    ops = [v for v in ns.values() if isinstance(v, Operator)]
    assert ops, "no Operator produced by the script"
    return ops[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        from math import pi
        # Reference: direct application of controlled-RZ gates with control = qae[0]
        qae = QuantumRegister(2, 'qae')
        reg_b = QuantumRegister(2, 'b')
        ref = QuantumCircuit(qae, reg_b)
        ref.crz(pi/2, qae[0], reg_b[0])
        ref.crz(pi/4, qae[0], reg_b[1])
        expected = Operator(ref)

        uni = _last_operator(MUT)
        self.assertEqual(uni.dim, expected.dim)
        self.assertTrue(np.allclose(uni.data, expected.data, atol=1e-8),
                        "resulting operator does not match intended controlled-RZ circuit")

if __name__ == '__main__':
    unittest.main(argv=[''])
