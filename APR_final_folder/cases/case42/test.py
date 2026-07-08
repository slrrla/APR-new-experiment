# intent: retrieve measurement counts via result.get_counts() (get_data was removed) and compute n0/n1 ratio without AttributeError
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_42.py"))  # code under test

class Test(unittest.TestCase):
    def test_intent(self):
        # The buggy version calls result.get_data(...) which does not exist on
        # Result objects -> runpy propagates AttributeError -> test fails (bug found).
        # The fixed version uses result.get_counts() and runs to completion,
        # accumulating n0 and n1 and computing p = n0/n1.
        try:
            ns = runpy.run_path(MUT)
        except AttributeError as e:
            self.fail("MUT raised AttributeError (get_data removed): %s" % e)

        # Intended observables: counts of '1000' and '1100' were summed over 10 runs,
        # and a ratio p was computed. Assert these exist and are consistent.
        self.assertIn('n0', ns, "n0 not defined")
        self.assertIn('n1', ns, "n1 not defined")
        self.assertIn('p', ns, "ratio p not defined")

        n0, n1, p = ns['n0'], ns['n1'], ns['p']
        self.assertIsInstance(n0, (int, float))
        self.assertIsInstance(n1, (int, float))
        self.assertGreaterEqual(n0, 0)
        self.assertGreaterEqual(n1, 0)
        # p must be the ratio n0/n1 (only meaningful when n1 != 0)
        if n1 != 0:
            self.assertAlmostEqual(p, n0 / n1, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
