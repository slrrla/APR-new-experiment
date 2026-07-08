# intent: build a 2-qubit circuit and apply a Hadamard on qubit 0 (qr(0) is wrong: registers aren't callable)
# bug_type: CRASH
import os, runpy, unittest
import matplotlib
matplotlib.use("Agg")
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_24.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises TypeError at qr(0) -> test fails
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 2)
        self.assertEqual(qc.num_clbits, 2)
        # INTENT: exactly one Hadamard gate on qubit 0
        h_ops = [ci for ci in qc.data if ci[0].name == 'h']
        self.assertEqual(len(h_ops), 1)
        instr, qargs, _ = h_ops[0]
        self.assertEqual(qc.find_bit(qargs[0]).index, 0)

if __name__ == '__main__':
    unittest.main(argv=[''])
