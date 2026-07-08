# intent: execute a Hadamard-on-q0 circuit with Z-basis measurement; backend must be the backend object, not a string, so the job runs and get_counts returns a valid distribution over '00' and '01'
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_20.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        ns = runpy.run_path(MUT)  # buggy version passes backend='my_backend' -> raises here
        result = ns.get("result_1")
        test_Z = ns.get("test_Z")
        self.assertIsNotNone(result, "no result produced by the script")
        self.assertIsNotNone(test_Z, "no test_Z circuit produced")

        counts = result.get_counts(test_Z)
        self.assertIsInstance(counts, dict)

        # H on q0 with Z-basis measurement (q1 stays |0>): only '00' and '01' possible
        allowed = {'00', '01'}
        keys = set(k.replace(' ', '') for k in counts.keys())
        self.assertTrue(keys.issubset(allowed),
                        "unexpected measurement outcomes: %s" % keys)

        total = sum(counts.values())
        self.assertEqual(total, 1000)

        # roughly balanced 50/50 over the two allowed outcomes
        c00 = counts.get('00', 0)
        c01 = counts.get('01', 0)
        self.assertAlmostEqual(c00 / total, 0.5, delta=0.15)
        self.assertAlmostEqual(c01 / total, 0.5, delta=0.15)

if __name__ == '__main__':
    unittest.main(argv=[''])
