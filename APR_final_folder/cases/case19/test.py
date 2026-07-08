# intent: Operator.from_label only accepts single-qubit Pauli/Clifford labels ('I','X','Y','Z','H','S'); a two-qubit label like 'CX' is invalid and must raise, while valid labels build a Bell circuit
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_19.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises here -> test fails (bug found)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        # matplotlib may not be installed; qc.draw('mpl') would then fail for a
        # reason unrelated to the bug, so skip in that situation.
        try:
            import matplotlib  # noqa: F401
        except Exception:
            self.skipTest("matplotlib not available for qc.draw('mpl')")

        qc = _circuit(MUT)  # buggy 'CX' label -> QiskitError propagates -> FAIL
        self.assertEqual(qc.num_qubits, 2)

        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()
        # INTENT: H on q0 then CX(0,1) -> Bell pair -> only '00' and '11', each 0.5
        self.assertEqual(set(probs), {'00', '11'})
        for k in ('00', '11'):
            self.assertAlmostEqual(probs[k], 0.5, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
