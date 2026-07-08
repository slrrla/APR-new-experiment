# intent: EvolvedOp(0.5 * X).to_instruction() should produce a valid unitary (exp(-i*0.5*X)), not raise ExtensionError
# bug_type: CRASH
import os, runpy, unittest
import numpy as np
from scipy.linalg import expm
from qiskit.opflow import EvolvedOp, X
from qiskit.quantum_info import Operator

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        # Running the MUT must not raise (buggy bug.py raises ExtensionError here)
        runpy.run_path(MUT)

        # Independently verify the intended behavior of the operation under test:
        op = EvolvedOp(0.5 * X)
        # The intended unitary is exp(-i * 0.5 * X)
        inst = op.to_matrix_op().to_instruction()
        actual = Operator(inst).data

        X_mat = np.array([[0, 1], [1, 0]], dtype=complex)
        expected = expm(-1j * 0.5 * X_mat)

        # Compare up to global phase via equivalence
        self.assertTrue(Operator(actual).equiv(Operator(expected)))

if __name__ == '__main__':
    unittest.main(argv=[''])
