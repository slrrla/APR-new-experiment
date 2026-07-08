# intent: QASM generated from controlled-phase loop must round-trip through from_qasm_str without duplicate gate declaration errors
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


def _run(path):
    cwd = os.getcwd()
    try:
        os.chdir(CASE_DIR)
        ns = runpy.run_path(path)
    finally:
        os.chdir(cwd)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs


class Test(unittest.TestCase):
    def test_intent(self):
        circuits = _run(MUT)
        # The top-level 4-qubit circuit with the appended controlled-phase gates
        top = max(circuits, key=lambda c: c.num_qubits)
        self.assertEqual(top.num_qubits, 4)

        qasm = top.qasm()

        # INTENT: the produced QASM must be parseable (no duplicate gate declarations).
        rebuilt = QuantumCircuit.from_qasm_str(qasm)
        self.assertEqual(rebuilt.num_qubits, 4)

        # The bug: distinct gate definitions sharing the same name "U^1"
        # produce duplicate "gate U^1 ..." declarations the parser rejects.
        gate_decls = [line for line in qasm.splitlines() if line.strip().startswith("gate ")]
        names = []
        for line in gate_decls:
            tok = line.strip().split()[1]
            names.append(tok.split("(")[0])
        self.assertEqual(len(names), len(set(names)),
                         "duplicate gate declaration names in generated QASM")


if __name__ == '__main__':
    unittest.main(argv=[''])
