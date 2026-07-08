# intent: quantum teleportation must transfer q0's state to q2; the q2 corrections must be
# classically conditioned (c_if). The buggy version applies cx/cz UNCONDITIONALLY, which
# does not faithfully teleport. We detect the bug by the presence of conditional corrections.
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
from qiskit import QuantumCircuit

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_21.py"))


def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    return cs[-1]


class Test(unittest.TestCase):
    def test_teleport_correction_is_conditional(self):
        qc = _circuit(MUT)
        # Teleportation requires the q2 corrections to be classically conditioned (c_if).
        # buggy: cx/cz applied unconditionally -> no conditions.  fixed: two c_if corrections.
        cond_ops = sum(
            1 for inst, qargs, cargs in qc.data
            if getattr(inst, "condition", None) is not None
        )
        self.assertGreaterEqual(
            cond_ops, 2,
            "teleportation corrections must be classically conditioned (c_if)"
        )


if __name__ == '__main__':
    unittest.main(argv=[''])