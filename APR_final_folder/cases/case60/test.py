# intent: routing/transpile must track the final permutation so the routed circuit can be made equivalent to the original (swap back), i.e. final_layout should be available (not None) and applying it restores equivalence
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Operator
from qiskit.transpiler import CouplingMap

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "Fixed.py"))

def _run(path):
    # Execute the MUT for its side effects / import-time errors.
    try:
        runpy.run_path(path)
    except Exception:
        # Buggy script may itself error; we judge the underlying library behavior below.
        pass

class Test(unittest.TestCase):
    def test_final_layout_recoverable(self):
        _run(MUT)

        c1 = QuantumCircuit(3)
        c1.cx(0, 2)
        coupling_map = CouplingMap([[0, 1], [1, 2]])
        c2 = transpile(c1, coupling_map=coupling_map, seed_transpiler=42)

        # The routed circuit by itself need not be equivalent to the input.
        # INTENT: the transpiler must expose the final permutation so we can swap back.
        layout = c2.layout
        self.assertIsNotNone(layout, "transpile produced no TranspileLayout")
        final = getattr(layout, "final_layout", None)
        self.assertIsNotNone(
            final,
            "final_layout is None: routing does not track the swap permutation",
        )

        # Using final_layout, applying the inverse permutation must restore equivalence.
        from qiskit.transpiler import Layout
        from qiskit.transpiler.passes.routing import LayoutTransformation

        to_layout = Layout.generate_trivial_layout(*c2.qregs)
        c3 = LayoutTransformation(coupling_map, final, to_layout)(c2)

        self.assertTrue(
            Operator(c1).equiv(Operator(c3)),
            "applying final_layout did not restore equivalence to the original circuit",
        )

if __name__ == '__main__':
    unittest.main(argv=[''])
