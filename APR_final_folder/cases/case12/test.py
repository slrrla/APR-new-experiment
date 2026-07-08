# intent: measuring a circuit that already has a 2-bit classical register should NOT add a redundant new register; only one 2-bit classical register should be used
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_12.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # 2 qubits expected
        self.assertEqual(qc.num_qubits, 2)
        # INTENT: no redundant extra classical register; total clbits must stay 2
        self.assertEqual(qc.num_clbits, 2,
                         "measure should reuse existing 2-bit register, not add a new one")
        # only the pre-existing 'creg' register should be present
        self.assertEqual(len(qc.cregs), 1)
        self.assertEqual(qc.cregs[0].name, 'creg')
        self.assertEqual(qc.cregs[0].size, 2)
        # there should be exactly 2 measure operations
        n_measure = sum(1 for inst in qc.data if inst[0].name == 'measure')
        self.assertEqual(n_measure, 2)

if __name__ == '__main__':
    unittest.main(argv=[''])
