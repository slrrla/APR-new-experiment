# intent: MaximumLikelihoodAmplitudeEstimation on a 3SAT-style problem should estimate amplitude ~0.125
# bug_type: WRONG_OUTPUT
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

def _run(path):
    ns = runpy.run_path(path)
    return ns

class Test(unittest.TestCase):
    def test_mlae_estimation(self):
        # The buggy script uses a PhaseOracle from a DIMACS file path that
        # (a) requires tweedledum / the example file, and
        # (b) yields a wrong MLAE estimation (~0.49 instead of ~0.125).
        # Loading the buggy script either raises (file/dep missing) -> bug found,
        # or completes without leaving a correct MLAE result behind.
        ns = _run(MUT)

        # The fixed script binds the MLAE estimation to result2.
        result2 = ns.get("result2", None)
        self.assertIsNotNone(
            result2,
            "script did not produce a MaximumLikelihoodAmplitudeEstimation result (result2)",
        )
        est = float(result2.estimation)

        # INTENT: the true amplitude for this problem is 0.125.
        self.assertAlmostEqual(est, 0.125, delta=0.05)

if __name__ == '__main__':
    unittest.main(argv=[''])
