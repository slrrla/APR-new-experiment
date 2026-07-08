# intent: circuit.initialize('+++') should produce the |+++> statevector via simulation, not crash
# bug_type: CRASH
import os, runpy, unittest
import numpy as np

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

def _run(path):
    try:
        import qiskit.providers.aer  # noqa: F401
    except Exception as e:
        raise unittest.SkipTest("qiskit-aer not available: %s" % e)
    ns = runpy.run_path(path)  # buggy version raises QiskitError here -> test fails
    return ns

class Test(unittest.TestCase):
    def test_intent(self):
        ns = _run(MUT)
        sv = ns.get("sv")
        self.assertIsNotNone(sv, "script did not produce a statevector 'sv'")
        data = np.asarray(sv)
        self.assertEqual(data.shape[0], 8)
        # |+++> = uniform superposition over all 8 basis states, each amplitude 1/sqrt(8)
        expected = np.full(8, 1.0 / np.sqrt(8), dtype=complex)
        # allow global phase
        overlap = np.vdot(expected, data)
        self.assertAlmostEqual(abs(overlap), 1.0, places=7)
        for amp in data:
            self.assertAlmostEqual(abs(amp), 1.0 / np.sqrt(8), places=7)

if __name__ == '__main__':
    unittest.main(argv=[''])
