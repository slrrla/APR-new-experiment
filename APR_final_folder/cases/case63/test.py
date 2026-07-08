# intent: circuit should produce a meaningful superposition (h on q0) so both '0' and '1' outcomes appear on cr0
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # The intended circuit puts q0 into a superposition (Hadamard), so
        # before any conditional/measurement the state of q0 must be |+>,
        # giving probability 0.5 for both |0> and |1>.
        # The buggy circuit applies X (deterministic |1>), which is wrong.
        plain = QuantumCircuit(qc.num_qubits)
        # Reconstruct only the unconditional single-qubit ops acting on q0
        # up to (and excluding) measurement to inspect the prepared state.
        for inst, qargs, cargs in qc.data:
            if inst.name == 'measure':
                continue
            if getattr(inst, 'condition', None) is not None:
                continue
            qubit_indices = [qc.find_bit(q).index for q in qargs]
            plain.append(inst, qubit_indices)

        sv = Statevector.from_instruction(plain)
        probs = sv.probabilities_dict([0])
        self.assertAlmostEqual(probs.get('0', 0.0), 0.5, places=9)
        self.assertAlmostEqual(probs.get('1', 0.0), 0.5, places=9)

        # The conditional gate condition should be on a value that can actually
        # be satisfied by a single measured qubit (value 1, not 4).
        cond_vals = []
        for inst, _, _ in qc.data:
            cond = getattr(inst, 'condition', None)
            if cond is not None:
                cond_vals.append(cond[1])
        self.assertIn(1, cond_vals)
        self.assertNotIn(4, cond_vals)

if __name__ == '__main__':
    unittest.main(argv=[''])
