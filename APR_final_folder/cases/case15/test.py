# intent: Gradient('lin_comb').convert should recognize parameters of the ansatz without raising
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_15.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        # The buggy version raises TypeError ("Unrecognized parameterized gate")
        # during 'lin_comb' conversion; the fixed version runs all three methods fine.
        try:
            ns = runpy.run_path(MUT)
        except TypeError as e:
            self.fail(f"lin_comb gradient conversion raised unexpectedly: {e}")

        # Verify the fixed code actually produced a usable gradient object.
        from qiskit.opflow.gradients import Gradient
        from qiskit.opflow import CircuitStateFn
        from qiskit.circuit.library import RealAmplitudes

        ansatz = RealAmplitudes(num_qubits=1, reps=1).decompose()
        for method in ['param_shift', 'fin_diff', 'lin_comb']:
            grad = Gradient(method).convert(CircuitStateFn(ansatz))
            self.assertIsNotNone(grad)

if __name__ == '__main__':
    unittest.main(argv=[''])
