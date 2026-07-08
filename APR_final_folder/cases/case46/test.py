# intent: 5-qubit GHZ statevector should be a superposition of |00000> and |11111>, each amplitude 1/sqrt(2); measurement must not collapse it to a single basis state.
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
import numpy as np
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

def _statevector(path):
    ns = runpy.run_path(path)
    # find the executed statevector result
    sv = None
    for v in ns.values():
        try:
            arr = np.asarray(v, dtype=complex)
        except (TypeError, ValueError):
            continue
        if arr.ndim == 1 and arr.size == 32:
            sv = arr
    if sv is not None:
        return sv
    # fallback: rebuild from circuit minus measurements
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no statevector or QuantumCircuit produced"
    from qiskit.quantum_info import Statevector
    qc = cs[-1].remove_final_measurements(inplace=False)
    return np.asarray(Statevector.from_instruction(qc).data, dtype=complex)

class Test(unittest.TestCase):
    def test_intent(self):
        sv = _statevector(MUT)
        probs = np.abs(sv) ** 2
        # INTENT: GHZ -> only |00000> (index 0) and |11111> (index 31), each 0.5
        self.assertAlmostEqual(probs[0], 0.5, places=6)
        self.assertAlmostEqual(probs[31], 0.5, places=6)
        other = np.delete(probs, [0, 31])
        self.assertTrue(np.all(other < 1e-6),
                        "amplitude leaked outside |00000>/|11111> (collapsed by measurement)")

if __name__ == '__main__':
    unittest.main(argv=[''])
