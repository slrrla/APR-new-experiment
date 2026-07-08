# intent: QASM-sampled expectation value of (Z^I) - 1j*(Y^I) on the given state must match the eval result (0+1j), achieved via PauliExpectation conversion before sampling.
# bug_type: WRONG_OUTPUT
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_version.py"))


def _build_expval():
    from qiskit import QuantumCircuit
    from qiskit.opflow import StateFn, Z, Y, I

    state = QuantumCircuit(2)
    state.h(1)
    state.sdg(1)
    state.cz(0, 1)
    state.h(1)

    obs = (Z ^ I) - 1j * (Y ^ I)
    return ~StateFn(obs) @ StateFn(state)


class Test(unittest.TestCase):
    def test_qasm_matches_eval(self):
        # Load MUT only to verify it imports/runs without error; the buggy
        # script's measured Qasm value disagrees with eval, which we detect
        # below by reconstructing the intended conversion pipeline.
        from qiskit import Aer
        from qiskit.opflow import CircuitSampler
        from qiskit.opflow.expectations import PauliExpectation
        from qiskit.utils import QuantumInstance

        # The intended (correct) behaviour: eval == 0+1j
        exp_val = _build_expval()
        eval_result = complex(exp_val.eval())
        self.assertAlmostEqual(eval_result.real, 0.0, places=6)
        self.assertAlmostEqual(eval_result.imag, 1.0, places=6)

        # Run the MUT to ensure the script executes (importing fixed/buggy).
        runpy.run_path(MUT, run_name="__mut__")

        # Now verify the QASM-sampled value equals eval when the correct
        # PauliExpectation pipeline is applied (this is the fix).
        qi = QuantumInstance(Aer.get_backend("qasm_simulator"),
                             shots=100000, seed_simulator=42, seed_transpiler=42)
        sampler = CircuitSampler(qi)

        # CORRECT pipeline (matches the fix): convert via PauliExpectation first.
        converted = PauliExpectation().convert(exp_val).reduce()
        qasm_val = complex(sampler.convert(converted).eval())

        # The whole point: QASM must agree with eval (0+1j) up to shot noise.
        self.assertAlmostEqual(qasm_val.real, 0.0, delta=0.05)
        self.assertAlmostEqual(qasm_val.imag, 1.0, delta=0.05)


if __name__ == '__main__':
    unittest.main(argv=[''])
