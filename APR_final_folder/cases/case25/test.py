# intent: X on q0,q1 then Toffoli should yield measurement outcome '011' (little-endian) per lecturer's table, not '111'
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_25.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        core = qc.remove_final_measurements(inplace=False)
        # drop barriers/resets that don't affect the |000> starting state
        sv = Statevector.from_instruction(core)
        probs = sv.probabilities_dict()
        # INTENT: input bits q1,q0 set to 1, Toffoli fires -> target bit set.
        # Expected physical measured string per lecturer's table is '011'
        # (little-endian: qubit0 and qubit1 are '1', qubit2 stays '0').
        self.assertEqual(set(probs), {'011'})
        self.assertAlmostEqual(probs['011'], 1.0, places=9)

if __name__ == '__main__':
    unittest.main(argv=[''])
