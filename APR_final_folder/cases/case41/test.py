# intent: initialize a 2-qubit circuit in |10> and evolve at t=0 (identity evolution) -> statevector stays |10>
# bug_type: CRASH
import os, runpy, unittest
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_41.py"))

def _circuit(path):
    ns = runpy.run_path(path)  # buggy version raises during run -> test fails (bug found)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    # pick the top-level 2-qubit circuit (the main assembled one)
    mains = [c for c in cs if c.num_qubits == 2 and any(
        getattr(i.operation, "name", getattr(i[0], "name", "")) == "initialize"
        for i in c.data)]
    return mains[-1] if mains else cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        self.assertEqual(qc.num_qubits, 2)
        # strip measurements and simulate
        core = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(core)
        probs = sv.probabilities_dict()
        # INTENT: initial state |10>, target_time=0 -> all rotations cancel -> remains |10>
        self.assertEqual(max(probs, key=probs.get), '10')
        self.assertAlmostEqual(probs.get('10', 0.0), 1.0, places=7)
        for k, v in probs.items():
            if k != '10':
                self.assertAlmostEqual(v, 0.0, places=7)

if __name__ == '__main__':
    unittest.main(argv=[''])
