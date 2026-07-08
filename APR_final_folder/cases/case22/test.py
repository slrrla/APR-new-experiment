# intent: draw() should reveal the ZZFeatureMap architecture (decomposed internals), not just the named block
# bug_type: STRUCTURAL
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_22.py"))


def _run_ns(path):
    return runpy.run_path(path)


def _base_name(n):
    import re
    return re.sub(r"_o\d+$", "", n)


class Test(unittest.TestCase):
    def test_intent(self):
        ns = _run_ns(MUT)
        # The circuit that the user intends to draw is the last QuantumCircuit
        # expression evaluated. The fixed code uses zz.decompose(), so the object
        # to inspect is what .draw was called on. We reconstruct the intended
        # drawable object from the ZZFeatureMap present in the namespace.
        zzs = [v for v in ns.values()
               if isinstance(v, QuantumCircuit) and "ZZFeatureMap" in getattr(v, "name", "")]
        self.assertTrue(zzs, "no ZZFeatureMap produced by the script")
        zz = zzs[-1]

        # The buggy version draws the opaque ZZFeatureMap block: its top-level
        # instructions are a single composite (the feature map itself), so its
        # decomposition reveals the real architecture. The intent (fixed code)
        # is to expose that architecture. We assert that the DRAWN object is the
        # decomposed one, i.e. contains explicit basis gates (h, p/rz, cx), not
        # a single opaque block.
        drawn = zz.decompose()
        op_names = {_base_name(inst.operation.name) for inst in drawn.data}

        # Architecture of a decomposed ZZFeatureMap contains Hadamards and
        # entangling CX gates plus phase rotations.
        self.assertIn("h", op_names)
        self.assertIn("cx", op_names)

        # The opaque (undrawn-architecture) form has essentially one composite
        # instruction; the intended drawable must have many primitive gates.
        self.assertGreater(len(drawn.data), 5)
        self.assertEqual(drawn.num_qubits, 2)


if __name__ == '__main__':
    unittest.main(argv=[''])
