# intent: creating a controlled unitary from nested QuantumCircuit objects should work regardless of nesting depth
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

def _circuit(path):
    ns = runpy.run_path(path)   # buggy version raises QiskitError here -> test fails (bug found)
    qc = ns.get("qc")
    assert isinstance(qc, QuantumCircuit), "no top-level QuantumCircuit 'qc' produced"
    return qc

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 3)
        # The controlled-X structure: control qubit q0, inner_level.x(0) acts on q1.
        # Starting from |000>, the controlled op does nothing (control q0 = 0).
        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()
        self.assertEqual(set(probs), {'000'})
        self.assertAlmostEqual(probs['000'], 1.0, places=9)

        # Now exercise the controlled operation with control set to 1.
        qc2 = QuantumCircuit(3)
        qc2.x(0)  # set the control qubit (q0)
        qc2.compose(qc, inplace=True)
        sv2 = Statevector.from_instruction(qc2)
        probs2 = sv2.probabilities_dict()
        # control active -> inner x acts on q1 -> '010', q0 stays 1 -> '011'
        self.assertEqual(set(probs2), {'011'})
        self.assertAlmostEqual(probs2['011'], 1.0, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
