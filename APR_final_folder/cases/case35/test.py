# intent: transpiling meas_calibs with initial_layout must succeed; the layout must map each virtual qubit to a UNIQUE physical qubit (buggy version maps qreg[0] and qreg[5] both to 12 -> duplicate physical qubit -> transpile fails 'not a DAG')
# bug_type: CRASH
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_35.py"))

def _run(path):
    return runpy.run_path(path)  # buggy version raises during transpile -> test fails

class Test(unittest.TestCase):
    def test_intent(self):
        ns = _run(MUT)
        # The script must have produced calibration circuits and a layout.
        self.assertIn("meas_calibs", ns)
        meas_calibs = ns["meas_calibs"]
        self.assertTrue(len(meas_calibs) > 0)
        for c in meas_calibs:
            self.assertIsInstance(c, QuantumCircuit)

        # INTENT: a valid initial_layout maps each virtual qubit to a distinct physical qubit.
        layout = ns["layout"]
        phys = list(layout.values())
        self.assertEqual(len(phys), len(set(phys)),
                         "initial_layout maps two virtual qubits to the same physical qubit")

        # Re-transpile explicitly to confirm no 'not a DAG'/layout error is raised on the fix.
        from qiskit.compiler import transpile
        transpiled = transpile(meas_calibs, initial_layout=layout)
        if not isinstance(transpiled, list):
            transpiled = [transpiled]
        self.assertEqual(len(transpiled), len(meas_calibs))
        for tc in transpiled:
            self.assertIsInstance(tc, QuantumCircuit)

if __name__ == '__main__':
    unittest.main(argv=[''])
