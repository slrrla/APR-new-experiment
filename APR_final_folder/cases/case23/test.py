# intent: draw a 2-qubit/2-clbit circuit with mpl output and actually render the Figure (not print the Figure repr)
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
import matplotlib
matplotlib.use("Agg")
from qiskit import QuantumCircuit
from matplotlib.figure import Figure

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_23.py"))


class Test(unittest.TestCase):
    def test_intent(self):
        # Patch Figure.show so the fixed code (which calls .show()) does not
        # require an interactive backend; record that a real Figure was shown.
        shown = {"fig": None}
        orig_show = Figure.show

        def fake_show(self, *a, **k):
            shown["fig"] = self

        Figure.show = fake_show
        try:
            ns = runpy.run_path(MUT)
        finally:
            Figure.show = orig_show

        # The circuit itself must be the intended 2-qubit / 2-clbit circuit.
        cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
        self.assertTrue(cs, "no QuantumCircuit produced by the script")
        qc = cs[-1]
        self.assertEqual(qc.num_qubits, 2)
        self.assertEqual(qc.num_clbits, 2)

        # INTENT: the mpl figure must actually be rendered/shown, not just
        # printed as a 'Figure(...)' repr. The buggy version never calls
        # Figure.show(), so nothing is recorded here -> test fails.
        self.assertIsInstance(
            shown["fig"], Figure,
            "expected the mpl circuit Figure to be shown/rendered"
        )

        # And it must be a genuine drawing of this circuit (non-trivial figure).
        self.assertGreater(len(shown["fig"].axes), 0)


if __name__ == '__main__':
    unittest.main(argv=[''])
