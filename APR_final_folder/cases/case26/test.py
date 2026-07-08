# intent: entangle 2 qubits so measurement yields only opposite states |01> and |10>, each 50%
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_26.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        sv = Statevector.from_instruction(qc.remove_final_measurements(inplace=False))
        probs = sv.probabilities_dict()
        # INTENT: entangled anti-correlated pair -> only '01' and '10', each 0.5
        self.assertEqual(set(probs), {'01', '10'})
        for k in ('01', '10'):
            self.assertAlmostEqual(probs[k], 0.5, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
