# intent: measure q0->c2, q1->c1, q2->c0 so that after X(0),CX(0,1) the result reads '110'
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_31.py"))

def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        # State after X(0), CX(0,1): qubits q2 q1 q0 = 0 1 1
        # The measurement mapping must place these into classical bits so the
        # reported little-endian string (c2 c1 c0) equals '110'.
        # Build statevector over qubits, then apply the classical mapping the
        # circuit specifies via its measure instructions.
        no_meas = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(no_meas)
        qprobs = sv.probabilities_dict()
        # deterministic single basis state on qubits
        self.assertEqual(len(qprobs), 1)
        qstate = next(iter(qprobs))  # little-endian over qubits: char[-1]=q0
        # qstate should be '011' meaning q0=1,q1=1,q2=0
        self.assertEqual(qstate, '011')

        # Extract the qubit->clbit mapping from measure instructions.
        qubit_index = {qb: i for i, qb in enumerate(qc.qubits)}
        clbit_index = {cb: i for i, cb in enumerate(qc.clbits)}
        mapping = {}
        for instr, qargs, cargs in qc.data:
            if instr.name == 'measure':
                mapping[clbit_index[cargs[0]]] = qubit_index[qargs[0]]
        self.assertEqual(len(mapping), 3)

        # qstate string is little-endian over qubits: bit for qubit q is qstate[-1-q]
        def qbit(q):
            return int(qstate[-1 - q])

        # Build classical register bits, then form little-endian classical string.
        cbits = {c: qbit(mapping[c]) for c in range(3)}
        result = ''.join(str(cbits[c]) for c in (2, 1, 0))  # c2 c1 c0
        self.assertEqual(result, '110')

if __name__ == '__main__':
    unittest.main(argv=[''])
