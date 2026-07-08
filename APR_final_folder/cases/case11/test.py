# intent: a Parameter set as global_phase must appear in circuit.parameters and be bindable
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit.circuit import QuantumCircuit, Parameter

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_11.py"))

def _load(path):
    return runpy.run_path(path)

class Test(unittest.TestCase):
    def test_global_phase_parameter_tracked(self):
        ns = _load(MUT)
        circuit = ns.get("circuit")
        x = ns.get("x")
        self.assertIsNotNone(circuit, "no 'circuit' produced by the script")
        self.assertIsNotNone(x, "no Parameter 'x' produced by the script")

        # INTENT: after setting global_phase = x, 'x' must be in circuit.parameters
        param_names = {p.name for p in circuit.parameters}
        self.assertIn("x", param_names)

        # INTENT: the global_phase must still reference the unbound Parameter x
        self.assertIsInstance(circuit.global_phase, Parameter)
        self.assertEqual(circuit.global_phase.name, "x")

        # INTENT: binding x sets the numeric global phase correctly (non-inplace)
        bound = circuit.assign_parameters({x: 0.001}, inplace=False)
        self.assertAlmostEqual(float(bound.global_phase), 0.001, places=9)
        self.assertNotIn("x", {p.name for p in bound.parameters})

if __name__ == '__main__':
    unittest.main(argv=[''])
