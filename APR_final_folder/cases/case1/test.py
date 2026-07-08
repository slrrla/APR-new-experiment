# intent: ccx/cx should accept label and ctrl_state kwargs without raising TypeError
# bug_type: CRASH
import os, re, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_1.py"))

def _base(name):
    return re.sub(r'_o\d+$', '', name)

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises TypeError here -> bug detected
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 3)
        base_names = [_base(inst.operation.name) for inst in qc.data]
        # INTENT: a controlled-X (cx) and a doubly-controlled-X (ccx) get applied
        self.assertIn('cx', base_names)
        self.assertIn('ccx', base_names)
        # ccx must have an open control (ctrl_state applied)
        ccx = [inst.operation for inst in qc.data if _base(inst.operation.name) == 'ccx']
        self.assertTrue(ccx, "no ccx gate found")
        self.assertEqual(ccx[0].num_ctrl_qubits, 2)
        self.assertEqual(ccx[0].base_gate.name, 'x')

if __name__ == '__main__':
    unittest.main(argv=[''])
