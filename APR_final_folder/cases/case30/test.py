# intent: Grover search for f(x)=X1*!X2*X3 + X0*X1 over 4 search qubits should amplify the marked states, not skew toward a wrong distribution
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_30.py"))


def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]


def _marked(x0, x1, x2, x3):
    # f(x) = X1 * !X2 * X3  +  X0 * X1
    return ((x1 and (not x2) and x3) or (x0 and x1))


class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # Build state without measurements (reset stays; Statevector handles reset).
        core = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(core)
        probs = sv.probabilities_dict()

        # Total registers ordering: search(4) low bits, result(4 classical) ignored,
        # then m_qubit, then ancillaries. Qubits: search[0..3], m, anc[0..2] => 8 qubits.
        # We marginalize onto the search register (qubits 0..3, the 4 lowest).
        marg = {}
        for bitstr, p in probs.items():
            # bitstr is little-endian over all qubits; rightmost = qubit0
            key = bitstr[-4:]  # search_register bits, little-endian q3 q2 q1 q0? actually q3..q0
            marg[key] = marg.get(key, 0.0) + p

        # Determine marked vs unmarked total probability.
        marked_total = 0.0
        unmarked_total = 0.0
        for key, p in marg.items():
            # key little-endian: key[-1]=q0 ... key[0]=q3
            x0 = int(key[-1])
            x1 = int(key[-2])
            x2 = int(key[-3])
            x3 = int(key[-4])
            if _marked(x0, x1, x2, x3):
                marked_total += p
            else:
                unmarked_total += p

        # After a correct Grover with proper ancilla uncomputation, the marked
        # subspace should dominate. The buggy version fails to uncompute
        # ancillae, producing a skewed / non-amplified distribution.
        self.assertGreater(marked_total, 0.6)
        self.assertGreater(marked_total, unmarked_total)


if __name__ == '__main__':
    unittest.main(argv=[''])
