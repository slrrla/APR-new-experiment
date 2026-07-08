# intent: circuit should explore many computational-basis states (add H on all qubits), not just '0000'
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_39.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        bare = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(bare)
        probs = sv.probabilities_dict()
        # INTENT: without initial superposition all input qubits are |0>, so the
        # deterministic linear-reversible circuit maps |0000> -> |0000> only.
        # The fix adds H on every qubit, spreading probability over 16 basis states.
        nonzero = {k for k, p in probs.items() if p > 1e-9}
        self.assertGreater(len(nonzero), 1,
                           "circuit only produces one basis state; missing superposition")
        self.assertEqual(len(nonzero), 16)
        for k in nonzero:
            self.assertAlmostEqual(probs[k], 1.0 / 16, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
