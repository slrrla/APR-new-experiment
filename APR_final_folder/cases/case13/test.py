# intent: creating a controlled unitary from nested QuantumCircuits should work regardless of nesting depth
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_13.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises here -> test fails (bug found)
    if isinstance(ns.get("qc"), QuantumCircuit):
        return ns["qc"]
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return max(cs, key=lambda c: c.num_qubits)

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 3)

        # outer_level.control() adds ONE control qubit; appended on [0,1,2],
        # q0 is the control and q1,q2 are the outer target wires.
        controlled = next((inst for inst, _, _ in qc.data if inst.num_qubits == 3), None)
        self.assertIsNotNone(controlled, "no 3-qubit controlled gate found")

        # control OFF: |000> stays |000>.
        probs0 = Statevector.from_instruction(qc).probabilities_dict()
        self.assertEqual(set(probs0), {'000'})
        self.assertAlmostEqual(probs0['000'], 1.0, places=9)

        # control ON (q0=1): the inner X flips q1 -> '011' (q2 q1 q0 = 0 1 1).
        qc2 = QuantumCircuit(3)
        qc2.x(0)
        qc2.append(controlled, [0, 1, 2])
        probs1 = Statevector.from_instruction(qc2).probabilities_dict()
        self.assertEqual(set(probs1), {'011'})
        self.assertAlmostEqual(probs1['011'], 1.0, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])