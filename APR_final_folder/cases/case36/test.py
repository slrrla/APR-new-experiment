# intent: replace unsupported 'wait' gate with a delay (id/barrier) so the circuit simulates: X then RX(pi) on |0> returns near |0> (up to global phase)
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_36.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy 'wait' gate -> raises here -> bug detected
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        sv = Statevector.from_instruction(
            qc.remove_final_measurements(inplace=False))
        probs = sv.probabilities_dict()
        # INTENT: single qubit. X flips |0>->|1>, RX(pi) flips back -> ~|0>.
        self.assertEqual(qc.num_qubits, 1)
        self.assertAlmostEqual(probs.get('0', 0.0), 1.0, places=3)
        self.assertAlmostEqual(probs.get('1', 0.0), 0.0, places=3)

if __name__ == '__main__':
    unittest.main(argv=[''])
