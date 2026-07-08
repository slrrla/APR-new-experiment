# intent: CommutativeInverseCancellation must not crash on circuits containing a for_loop block; running the pass should succeed and the circuit should still execute.
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "Fixed.py"))


def _run(path):
    # The buggy script raises CircuitError during PassManager.run() at import/exec time,
    # which propagates here and makes the test fail (bug detected).
    return runpy.run_path(path)


class Test(unittest.TestCase):
    def test_intent(self):
        try:
            import qiskit_aer  # noqa: F401
        except Exception as e:
            self.skipTest("qiskit_aer not available: %r" % (e,))

        ns = _run(MUT)

        # The script must complete and produce a result dict of counts.
        result = ns.get("result")
        self.assertIsInstance(result, dict, "no counts result produced by the script")
        self.assertGreater(len(result), 0, "empty counts result")

        # Total shots should match the requested 10000.
        total = sum(result.values())
        self.assertEqual(total, 10000)


if __name__ == '__main__':
    unittest.main(argv=[''])
