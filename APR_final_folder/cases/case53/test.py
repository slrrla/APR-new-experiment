# intent: PauliEvolutionGate with MatrixExponential and a bound Parameter time should produce the correct unitary exp(-i * t * H)
# bug_type: CRASH
import os, runpy, unittest
import numpy as np
from scipy.linalg import expm
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))


def _bound_circuit(path):
    ns = runpy.run_path(path)  # buggy version raises during decompose -> test fails
    bound = ns.get("bound")
    assert isinstance(bound, QuantumCircuit), "no bound QuantumCircuit produced"
    return bound


class Test(unittest.TestCase):
    def test_intent(self):
        bound = _bound_circuit(MUT)
        # decompose to realize the synthesized definition (this is where the bug crashed)
        decomposed = bound.decompose()
        got = Operator(decomposed).data

        # Expected: exp(-i * t * H) with H = IXY + IYX - ZZI, t = 0.23
        I2 = np.eye(2)
        X = np.array([[0, 1], [1, 0]], dtype=complex)
        Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
        Z = np.array([[1, 0], [0, -1]], dtype=complex)

        def kron3(a, b, c):
            return np.kron(a, np.kron(b, c))

        H = kron3(I2, X, Y) + kron3(I2, Y, X) - kron3(Z, Z, I2)
        t = 0.23
        expected = expm(-1j * t * H)

        # allow global phase difference
        self.assertTrue(Operator(got).equiv(Operator(expected)),
                        "synthesized unitary does not match exp(-i t H)")


if __name__ == '__main__':
    unittest.main(argv=[''])
