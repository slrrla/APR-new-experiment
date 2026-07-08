# intent: run CDKMRippleCarryAdder on statevector simulator; buggy code runs an untranspiled circuit which fails on Aer, fixed transpiles first so it succeeds
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_4.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        # The buggy version submits a non-transpiled circuit (with a library
        # instruction Aer cannot directly run) -> job execution fails.
        # The fixed version transpiles first and the job completes successfully.
        ns = runpy.run_path(MUT)
        job = ns.get("job", None)
        self.assertIsNotNone(job, "script did not create a 'job' object")

        # Force the simulation to actually run and check it succeeded.
        try:
            result = job.result()
        except Exception as e:
            self.fail("simulation job failed to complete: %r" % (e,))

        self.assertTrue(getattr(result, "success", False),
                        "simulation did not complete successfully")

        # Intent: a statevector should have been produced (adder circuit ran).
        sv = result.get_statevector()
        self.assertEqual(len(sv), 2 ** 17)

if __name__ == '__main__':
    unittest.main(argv=[''])
