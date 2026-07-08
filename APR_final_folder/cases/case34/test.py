# intent: create Bell state (|01> + |10>)/sqrt(2) via H+CX on the correct initial label
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_34.py"))

def _statevector(path):
    ns = runpy.run_path(path)
    svs = [v for v in ns.values() if isinstance(v, Statevector)]
    assert svs, "no Statevector produced by the script"
    return svs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        sv = _statevector(MUT)
        probs = sv.probabilities_dict()
        # INTENT: Bell state (|01> + |10>)/sqrt(2)
        self.assertEqual(set(probs), {'01', '10'})
        for k in ('01', '10'):
            self.assertAlmostEqual(probs[k], 0.5, places=9)
        # phases: both amplitudes should be +1/sqrt(2) (equal sign, no minus)
        expected = Statevector([0, 1/2**0.5, 1/2**0.5, 0])
        self.assertTrue(sv.equiv(expected))
        # stricter: exact global-phase-free match (no relative minus sign)
        import numpy as np
        data = np.asarray(sv.data)
        # normalize global phase using the |01> amplitude
        amp01 = data[1]
        phase = amp01 / abs(amp01)
        norm = data / phase
        self.assertAlmostEqual(norm[1].real, 1/2**0.5, places=9)
        self.assertAlmostEqual(norm[2].real, 1/2**0.5, places=9)
        self.assertAlmostEqual(norm[1].imag, 0.0, places=9)
        self.assertAlmostEqual(norm[2].imag, 0.0, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
