# intent: condition an X gate on a single classical bit (c[0]) using c_if with a 1-bit register, then measure; buggy version has invalid syntax and wrong single 2-bit register
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.circuit import ClassicalRegister

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_33.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises SyntaxError here -> test fails (bug found)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)

        # INTENT: 1 qubit, and the conditioning must target a SINGLE classical bit.
        self.assertEqual(qc.num_qubits, 1)

        # There must be a conditioned X gate whose condition is on exactly one classical bit.
        conditioned = []
        for instr, qargs, cargs in qc.data:
            cond = getattr(instr, "condition", None)
            if cond is not None:
                conditioned.append((instr, cond))

        self.assertTrue(conditioned, "no conditioned instruction found")

        # Find the conditioned X gate.
        x_conds = [(instr, cond) for instr, cond in conditioned
                   if instr.name.lower() in ("x", "cx") or instr.name.lower().startswith("x")]
        self.assertTrue(x_conds, "no conditioned X gate found")

        instr, cond = x_conds[0]
        target, value = cond

        # Condition value must be 0 (act X when the measured bit collapsed to zero).
        self.assertEqual(value, 0)

        # Condition target must reference exactly ONE classical bit, not a 2-bit register.
        if isinstance(target, ClassicalRegister):
            self.assertEqual(target.size, 1)
        else:
            # single Clbit / Bit
            self.assertFalse(isinstance(target, (list, tuple)) and len(target) > 1)

        # There should be two measurements in the circuit.
        n_meas = sum(1 for instr, _, _ in qc.data if instr.name == "measure")
        self.assertEqual(n_meas, 2)

if __name__ == '__main__':
    unittest.main(argv=[''])
