# intent: Gradient('lin_comb').convert must recognize parameters of RealAmplitudes ansatz without error
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "Fixed.py"))  # code under test

class Test(unittest.TestCase):
    def test_lin_comb_recognizes_parameters(self):
        from qiskit.opflow import OperatorBase
        # Running the buggy script raises TypeError("Unrecognized parameterized gate")
        # during the 'lin_comb' iteration -> propagates here -> test fails (bug found).
        ns = runpy.run_path(MUT)
        # The correct version completes; 'grad' is bound to the last (lin_comb) gradient op.
        self.assertIn('grad', ns, "script did not produce a gradient operator")
        self.assertIsInstance(ns['grad'], OperatorBase)

if __name__ == '__main__':
    unittest.main(argv=[''])
