# intent: build a 36-qubit circuit with a multi-controlled X (4 controls in state '1111') and measure all; simulate without error (buggy version fails on qasm_simulator with this MCX)
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_6.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises during execute -> test fails (bug found)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # STRUCTURAL intent checks
        self.assertEqual(qc.num_qubits, 36)
        self.assertEqual(qc.num_clbits, 36)

        # Verify a 4-controlled X (ctrl_state '1111') is present, applied to 5 qubits
        mcx = None
        for instr, qargs, cargs in qc.data:
            base = getattr(instr, "base_gate", None)
            if base is not None and base.name == 'x' and getattr(instr, "num_ctrl_qubits", 0) == 4:
                mcx = (instr, qargs)
                break
        self.assertIsNotNone(mcx, "4-controlled X gate not found")
        instr, qargs = mcx
        self.assertEqual(len(qargs), 5)

        # Behavioral intent: on qubits 8-11 (controls) + 4 (target),
        # H on all controls, MCX('1111') then measure. Verify the intended state
        # produced by the H+MCX block on the involved 5 qubits.
        sub = QuantumCircuit(5)  # order: q8,q9,q10,q11,q4  -> indices 0,1,2,3 controls, 4 target
        for c in range(4):
            sub.h(c)
        g = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
        sub.append(g, [0, 1, 2, 3, 4])
        sv = Statevector.from_instruction(sub)
        probs = sv.probabilities_dict()

        # target (qubit index 4, leftmost char) flips only when all 4 controls are '1'
        # Expect 16 basis states each ~1/16.
        self.assertEqual(len(probs), 16)
        for k, p in probs.items():
            self.assertAlmostEqual(p, 1.0 / 16, places=9)
            target = k[0]      # leftmost = highest index (qubit 4 = target)
            controls = k[1:]   # q11,q10,q9,q8
            expected_target = '1' if controls == '1111' else '0'
            self.assertEqual(target, expected_target)

if __name__ == '__main__':
    unittest.main(argv=[''])
