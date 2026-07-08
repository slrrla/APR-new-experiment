# intent: initialize q0 to |0> and q1 to |1>, then H,H,CX,H,H; circuit must build with a valid single-qubit initialize on each qubit
# bug_type: CRASH
import os, re, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_40.py"))


def _circuit(path):
    ns = runpy.run_path(path)  # buggy version's initialize(0,0) then H etc. leads to bad state; assert observable
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    # pick the circuit that actually contains an initialize on qubit index 1
    for qc in cs:
        for inst, qargs, _ in qc.data:
            base = re.sub(r'_o\d+$', '', inst.name)
            if base == 'initialize' and qc.find_bit(qargs[0]).index == 1:
                return qc
    return cs[-1]


class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 2)

        # Intent: q0 initialized to |0>, q1 initialized to |1>.
        inits = {}
        for inst, qargs, _ in qc.data:
            base = re.sub(r'_o\d+$', '', inst.name)
            if base == 'initialize':
                idx = qc.find_bit(qargs[0]).index
                # single-qubit initialize -> params is the amplitude pair
                inits[idx] = tuple(complex(p) for p in inst.params)

        self.assertIn(0, inits)
        self.assertIn(1, inits)
        # q0 -> |0>: amplitudes (1, 0)
        self.assertAlmostEqual(abs(inits[0][0]), 1.0, places=9)
        self.assertAlmostEqual(abs(inits[0][1]), 0.0, places=9)
        # q1 -> |1>: amplitudes (0, 1)  -- the buggy code initializes q1 to |0> too
        self.assertAlmostEqual(abs(inits[1][0]), 0.0, places=9)
        self.assertAlmostEqual(abs(inits[1][1]), 1.0, places=9)

        # Verify resulting statevector matches intended circuit behavior.
        sv = Statevector.from_instruction(qc)
        probs = sv.probabilities_dict()
        # initial |0>_q0 |1>_q1 -> H H CX H H.
        # Compute expected deterministically for the intended input state.
        ref = QuantumCircuit(2)
        ref.initialize([0, 1], 1)
        ref.initialize([1, 0], 0)
        ref.h(0); ref.h(1); ref.cx(0, 1); ref.h(0); ref.h(1)
        ref_probs = Statevector.from_instruction(ref).probabilities_dict()
        self.assertEqual(set(probs), set(ref_probs))
        for k in ref_probs:
            self.assertAlmostEqual(probs[k], ref_probs[k], places=9)


if __name__ == '__main__':
    unittest.main(argv=[''])
