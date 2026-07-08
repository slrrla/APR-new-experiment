# intent: from_qasm_str must build a circuit with 1 qreg, 1 creg and a measure op; used as staticmethod
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_5.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    # the intended circuit is the one populated from the qasm (has ops/registers)
    populated = [c for c in cs if c.num_qubits == 1 and len(c.data) >= 1]
    assert populated, "no QuantumCircuit correctly parsed from the qasm string"
    return populated[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # INTENT: qasm defines qreg q[1], creg c[1], measure q -> c
        self.assertEqual(qc.num_qubits, 1)
        self.assertEqual(qc.num_clbits, 1)
        opnames = [inst[0].name for inst in qc.data]
        self.assertIn('measure', opnames)
        text = qc.qasm()
        self.assertIn('qreg q[1];', text)
        self.assertIn('creg c[1];', text)
        self.assertIn('measure q[0] -> c[0];', text)

if __name__ == '__main__':
    unittest.main(argv=[''])
