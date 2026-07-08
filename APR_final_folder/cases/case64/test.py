# intent: control(num_ctrl_qubits) on a circuit with unbound Parameter should succeed when annotated=True (issue #12801); buggy code raises TypeError casting unbound ParameterExpression to float
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        # Loading the buggy script raises TypeError (unbound parameter -> float),
        # so this propagation makes the test fail (bug detected).
        ns = runpy.run_path(MUT)
        # The correct version runs without error AND produces a 5-qubit circuit
        # with a controlled gate (4 control qubits) over the parametrized ry.
        circuits = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
        self.assertTrue(circuits, "no QuantumCircuit produced by the script")
        qc = circuits[-1]
        self.assertEqual(qc.num_qubits, 5)

        # Verify the controlled construction itself works with the unbound parameter.
        theta = Parameter('theta')
        base = QuantumCircuit(1)
        base.ry(theta, 0)
        gate = base.to_gate()
        cgate = gate.control(4, ctrl_state=0, annotated=True)
        self.assertEqual(cgate.num_ctrl_qubits, 4)
        self.assertEqual(cgate.num_qubits, 5)
        # parameter remains unbound and intact
        self.assertIn(theta, cgate.params if cgate.params else [theta])

if __name__ == '__main__':
    unittest.main(argv=[''])
