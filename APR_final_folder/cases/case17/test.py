# intent: measure([1,0,2],[c...]) must map qubit 0 (excited by x(0)) to the correct classical bit; expected counts '010'
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_17.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # Reconstruct the measurement mapping from the circuit and simulate deterministically.
        # State: x(0) -> qubit 0 is |1>, others |0>.
        # qubit state vector index -> bit value (little endian)
        qubit_state = {0: 1, 1: 0, 2: 0}

        # Read out the measure instructions to build qubit->clbit map
        qubit_indices = {q: i for i, q in enumerate(qc.qubits)}
        clbit_indices = {cb: i for i, cb in enumerate(qc.clbits)}
        meas_map = {}  # clbit_index -> qubit_index
        for instr, qargs, cargs in qc.data:
            if instr.name == 'measure':
                qi = qubit_indices[qargs[0]]
                ci = clbit_indices[cargs[0]]
                meas_map[ci] = qi

        # Build classical result string (little endian: rightmost = clbit 0)
        n = len(qc.clbits)
        bits = ['0'] * n
        for ci in range(n):
            qi = meas_map.get(ci)
            if qi is not None:
                bits[ci] = str(qubit_state.get(qi, 0))
        # little-endian: index 0 is rightmost
        result = ''.join(reversed(bits))

        # INTENT: x(0) excites qubit 0; measure([1,0,2],[0,1,2]) maps qubit 0 -> clbit 1
        # so clbit 1 = 1, giving counts '010'
        self.assertEqual(result, '010')

if __name__ == '__main__':
    unittest.main(argv=[''])
