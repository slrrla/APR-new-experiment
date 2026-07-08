# intent: build the state prep + INVERSE QFT correctly; the buggy version applies a hand-written IQFT that is actually a forward QFT (wrong function), producing a different measurement distribution than the true inverse QFT
# bug_type: WRONG_OUTPUT
import os, runpy, unittest
import numpy as np
from math import pi, pow
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_27.py"))


def _circuit(path):
    ns = runpy.run_path(path)
    cs = [v for v in ns.values() if isinstance(v, QuantumCircuit)]
    assert cs, "no QuantumCircuit produced by the script"
    # pick the main circuit: has classical bits (the one being measured)
    measured = [c for c in cs if c.num_clbits > 0]
    return measured[-1] if measured else cs[-1]


def _reference_probs():
    """Intended state: state prep followed by the TRUE inverse QFT (n=3)."""
    n = 3
    qc = QuantumCircuit(n)
    # state preparation from the script
    qc.h(range(n))
    qc.z(2)
    qc.s(1)
    qc.z(0)
    qc.t(0)

    # forward QFT circuit as written in the code (this is the piece that,
    # when inverted, gives the intended IQFT)
    fwd = QuantumCircuit(n)
    for i in range(int(n / 2)):
        fwd.swap(i, n - 1 - i)
    for i in range(n):
        fwd.h(i)
        for j in range(i + 1, n, 1):
            fwd.cu1(-pi / pow(2, j - i), j, i)
    iqft = fwd.inverse()
    qc.compose(iqft, inplace=True)

    sv = Statevector.from_instruction(qc)
    return sv.probabilities_dict()


class Test(unittest.TestCase):
    def test_intent(self):
        qc = _circuit(MUT)
        stripped = qc.remove_final_measurements(inplace=False)
        sv = Statevector.from_instruction(stripped)
        probs = sv.probabilities_dict()

        expected = _reference_probs()

        all_keys = set(probs) | set(expected)
        for k in all_keys:
            self.assertAlmostEqual(
                probs.get(k, 0.0), expected.get(k, 0.0), places=7,
                msg="probability mismatch for basis state %s" % k,
            )


if __name__ == '__main__':
    unittest.main(argv=[''])
