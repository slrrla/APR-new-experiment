# intent: substitute_node_with_dag must keep the base ghz gate on the correct wires
# (control on qr[3]=[3,1,0,2] -> base gate acts on qr[1],qr[0],qr[2]) not shuffle them.
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.dagcircuit import DAGCircuit
from qiskit.converters import dag_to_circuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_7.py"))

def _final_circuit(path):
    ns = runpy.run_path(path)
    # The final result is the substituted `dag`, NOT the intermediate `unctl_dag`.
    dag = ns.get("dag")
    if isinstance(dag, DAGCircuit):
        return dag_to_circuit(dag)
    dags = [v for v in ns.values() if isinstance(v, DAGCircuit)]
    if dags:
        return dag_to_circuit(dags[0])
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]

class Test(unittest.TestCase):
    def test_intent(self):
        qc = _final_circuit(MUT)
        self.assertEqual(qc.num_qubits, 4)
        ghz_instrs = [ci for ci in qc.data if ci[0].name == 'ghz']
        self.assertEqual(len(ghz_instrs), 1, "expected exactly one ghz gate")
        _, qargs, _ = ghz_instrs[0]
        self.assertEqual(len(qargs), 3, "ghz gate should act on 3 qubits (control removed)")
        qubit_index = {q: i for i, q in enumerate(qc.qubits)}
        acted = [qubit_index[q] for q in qargs]
        self.assertEqual(acted, [1, 0, 2],
                         "base ghz gate wires shuffled; expected qr[1],qr[0],qr[2]")
        touched = set()
        for _, qargs2, _ in qc.data:
            for q in qargs2:
                touched.add(qubit_index[q])
        self.assertNotIn(3, touched, "qr[3] should be idle after removing control")

if __name__ == '__main__':
    unittest.main(argv=[''])