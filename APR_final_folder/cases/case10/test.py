# intent: decomposing a U1 gate should not turn it into a U3 gate; the single-qubit gate must remain a phase (u1/p) gate, not become u3
# bug_type: WRONG_OUTPUT
import os, runpy, unittest, re
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_10.py"))

def _base(name):
    return re.sub(r'_o\d+$', '', name)

def _decomposed(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    qc = cs[-1]
    # Emulate what the buggy script prints: the decomposed circuit.
    return qc.decompose()

class Test(unittest.TestCase):
    def test_u1_not_u3(self):
        dec = _decomposed(MUT)
        names = [_base(inst.operation.name) if hasattr(inst, "operation")
                 else _base(inst[0].name) for inst in dec.data]
        # There should be exactly one single-qubit rotation gate.
        self.assertEqual(len([n for n in names if n not in ('barrier',)]), 1)
        gate = names[0]
        # INTENT: a U1(0.24) must remain a phase gate (u1/p/u), NOT be promoted to u3.
        self.assertNotIn('u3', names)
        self.assertIn(gate, ('u1', 'p', 'u'))

if __name__ == '__main__':
    unittest.main(argv=[''])
