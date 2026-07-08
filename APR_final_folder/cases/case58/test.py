# intent: get the unitary of a circuit containing a Diagonal gate; transpiling before running on the unitary_simulator must succeed and yield the diagonal operator
# bug_type: CRASH
import os, runpy, unittest
import numpy as np

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


class Test(unittest.TestCase):
    def test_intent(self):
        try:
            import qiskit_aer  # noqa: F401
            from qiskit import Aer
            Aer.get_backend('unitary_simulator')
        except Exception as e:
            self.skipTest("Aer unitary_simulator unavailable: %r" % e)

        captured = {}
        _orig_print = print

        import builtins
        def _cap(*args, **kwargs):
            if args:
                captured["last"] = args[0]
            return _orig_print(*args, **kwargs)

        old = builtins.print
        builtins.print = _cap
        try:
            # buggy version raises QiskitError here -> test fails (bug found)
            runpy.run_path(MUT)
        finally:
            builtins.print = old

        result = captured.get("last")
        self.assertIsNotNone(result, "script produced no unitary output")

        # Diagonal([1,1,-1,1,1,1,1,1]) -> 8x8 diagonal unitary
        U = np.asarray(result, dtype=complex)
        self.assertEqual(U.shape, (8, 8))

        expected_diag = np.array([1, 1, -1, 1, 1, 1, 1, 1], dtype=complex)
        # off-diagonal entries must be (near) zero
        off = U - np.diag(np.diag(U))
        self.assertTrue(np.allclose(off, 0, atol=1e-2),
                        "unitary is not diagonal")
        self.assertTrue(np.allclose(np.diag(U), expected_diag, atol=1e-2),
                        "diagonal entries do not match expected Diagonal gate")


if __name__ == '__main__':
    unittest.main(argv=[''])
