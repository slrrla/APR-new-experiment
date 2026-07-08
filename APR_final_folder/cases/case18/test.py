# intent: Bell circuit executed via execute() with shots keyword should run and yield only '00' and '11' counts
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_18.py"))

def _circuit(path):
    ns = runpy.run_path(path, run_name="__main__")  # buggy passes shots positionally -> raises
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        sv = Statevector.from_instruction(qc.remove_final_measurements(inplace=False))
        probs = sv.probabilities_dict()
        # INTENT: Bell pair on q0,q1 -> only '00' and '11', each 0.5
        self.assertEqual(set(probs), {'00', '11'})
        for k in ('00', '11'):
            self.assertAlmostEqual(probs[k], 0.5, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
