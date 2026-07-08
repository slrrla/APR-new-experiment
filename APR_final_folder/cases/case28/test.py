# intent: apply an identity gate to a single-qubit circuit; the method is `id` (old `iden` was removed)
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_28.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises AttributeError here -> test fails
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 1)
        names = [instr.operation.name if hasattr(instr, "operation") else instr[0].name
                 for instr in qc.data]
        self.assertIn("id", names)
        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()
        self.assertAlmostEqual(probs.get('0', 0.0), 1.0, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
