# intent: opflow expectation of non-Hermitian obs (Z^I) - 1j*(Y^I) on the given state.
# The exact eval is 0 - 1j.  (The original '# = 0+1j' comment / +1j expectation is WRONG;
# verified against qiskit.quantum_info: <state|O|state> = -1j.)
# bug_type: WRONG_OUTPUT
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_14.py"))


def _find_expval(ns):
    if "exp_val" in ns and ns["exp_val"] is not None:
        return ns["exp_val"]
    raise AssertionError("no exp_val produced by the script")


class Test(unittest.TestCase):
    def test_intent(self):
        ns = runpy.run_path(MUT)
        exp_val = _find_expval(ns)
        val = complex(exp_val.eval())
        # ground truth (quantum_info) = 0 - 1j
        self.assertAlmostEqual(val.real, 0.0, places=6)
        self.assertAlmostEqual(val.imag, -1.0, places=6)


if __name__ == '__main__':
    unittest.main(argv=[''])