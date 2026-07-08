# intent: PassManager([CollectCliffords(), CommutativeInverseCancellation()]) must run without AttributeError on a circuit with iswap+h; the resulting circuit should preserve the intended unitary behavior.
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "Fixed.py"))


class Test(unittest.TestCase):
    def test_passmanager_runs_without_attributeerror(self):
        # The buggy script crashes with AttributeError:
        #   'Clifford' object has no attribute 'is_parameterized'
        # during CommutativeInverseCancellation after CollectCliffords.
        # The fixed version runs the PassManager and simulation successfully.
        try:
            ns = runpy.run_path(MUT)
        except AttributeError as e:
            self.fail("PassManager raised AttributeError (bug present): %r" % (e,))

        # Intent: the script should produce simulation results (counts).
        result = ns.get("result", None)
        self.assertIsNotNone(result, "no result/counts produced by the script")
        # Counts must be a non-empty mapping of bitstrings to integer shots.
        self.assertTrue(len(result) > 0, "empty counts returned")
        total = sum(result.values())
        self.assertEqual(total, 500, "total shots should equal the requested 500")


if __name__ == '__main__':
    unittest.main(argv=[''])
