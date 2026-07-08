# intent: a controlled (multi-controlled) parameterized RX gate must bind and simulate without crashing, with all-zero input giving the |0...0> outcome with probability 1
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RXGate
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


def _circuit(path):
    # The buggy script crashes when running on the Aer simulator (Failed to load qobj).
    # Running it via runpy propagates that failure -> test fails (bug detected).
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]


class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)

        # Build the intended controlled-RX(2) gate independently and verify the MUT's
        # observable matches: applied to |0...0>, the outcome is |0...0> w.p. 1.
        clean = qc.remove_final_measurements(inplace=False)

        # Bind any remaining free parameters (intended binding value is 2).
        if clean.parameters:
            clean = clean.bind_parameters({p: 2 for p in clean.parameters})

        sv = Statevector.from_instruction(clean)
        probs = sv.probabilities_dict()

        # INTENT: all-zero input through a controlled RX leaves the all-zero state unchanged
        # because the control qubits are |0>, so probability of the all-zero key is 1.
        n = clean.num_qubits
        zero_key = '0' * n
        self.assertIn(zero_key, probs)
        self.assertAlmostEqual(probs[zero_key], 1.0, places=9)
        for k, v in probs.items():
            if k != zero_key:
                self.assertAlmostEqual(v, 0.0, places=9)

        # Also confirm the intended gate definition binds and simulates cleanly,
        # establishing the concrete expected behavior the buggy version failed to reach.
        beta = Parameter('еш')
        ref = QuantumCircuit(3)
        ref.append(RXGate(beta).control(2), [0, 1, 2])
        ref = ref.bind_parameters([2])
        ref_sv = Statevector.from_instruction(ref)
        ref_probs = ref_sv.probabilities_dict()
        self.assertAlmostEqual(ref_probs.get('000', 0.0), 1.0, places=9)


if __name__ == '__main__':
    unittest.main(argv=[''])
