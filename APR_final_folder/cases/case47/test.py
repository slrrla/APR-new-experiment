# intent: measure(q,c) must respect qubit->clbit ordering; x(0) then measuring qubit0 into clbit1 gives '010'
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

        # Determine mapping qubit->clbit from the measure instructions.
        qubit_index = {q: i for i, q in enumerate(qc.qubits)}
        clbit_index = {c: i for i, c in enumerate(qc.clbits)}
        meas_map = {}
        for inst, qargs, cargs in qc.data:
            if inst.name == "measure":
                meas_map[qubit_index[qargs[0]]] = clbit_index[cargs[0]]

        self.assertTrue(meas_map, "no measurements found")

        # Compute the prepared statevector (only x(0) before measurement).
        pre = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(pre)
        probs = sv.probabilities_dict()
        self.assertEqual(len(probs), 1, "expected a deterministic state")
        qubit_bitstring = next(iter(probs))  # little-endian: rightmost = qubit0

        # qubit i has value:
        qval = {i: int(qubit_bitstring[::-1][i]) for i in range(qc.num_qubits)}

        # Build expected classical bitstring using the measure mapping.
        cval = [0] * qc.num_clbits
        for qb, cb in meas_map.items():
            cval[cb] = qval[qb]
        expected = "".join(str(b) for b in reversed(cval))

        # INTENT: x(0) sets qubit0=1; measure([1,0,2]->[0,1,2]) routes qubit0 to clbit1 => '010'
        self.assertEqual(expected, "010")


if __name__ == '__main__':
    unittest.main(argv=[''])
