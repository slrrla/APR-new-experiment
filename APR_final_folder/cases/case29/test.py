# intent: 3-qubit QPE with theta=0.78. q0 carries the largest controlled-U power, so q0 is
# the phase MSB. The closest 3-bit estimate 0.75 = 0.110 (q0 q1 q2), which prints as the
# counts/statevector string '011' (order q2 q1 q0). The original '110' expectation read the
# bit order backwards. The buggy inverse-QFT yields a different dominant reading ('010').
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_29.py"))


def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]


class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        core = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(core)
        probs = sv.probabilities_dict()

        # 4 qubits: q(0..2) then s(3). String is 's q2 q1 q0'; drop s, keep the ancilla.
        ancilla_probs = {}
        for bitstr, p in probs.items():
            ancilla = bitstr[1:]           # 'q2 q1 q0'
            ancilla_probs[ancilla] = ancilla_probs.get(ancilla, 0.0) + p

        best = max(ancilla_probs, key=ancilla_probs.get)

        # q0 is the phase MSB, so phase bits = reverse of the 'q2 q1 q0' string.
        estimate = int(best[::-1], 2) / (2 ** 3)

        # theta=0.78 -> closest 3-bit phase 0.75 = 0.110 -> string '011'.
        self.assertEqual(best, '011')
        self.assertAlmostEqual(estimate, 0.75, places=9)
        self.assertGreater(ancilla_probs['011'], 0.5)


if __name__ == '__main__':
    unittest.main(argv=[''])