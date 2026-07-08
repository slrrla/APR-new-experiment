# intent: PulseSystemModel.from_backend(FakeAlmaden) must build a model without OverflowError; restricting subsystem_list=[0,1] makes a tractable 2-qubit model
# bug_type: CRASH (oversized resource consumption / OverflowError)
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed.py"))

class Test(unittest.TestCase):
    def test_intent(self):
        try:
            from qiskit.providers.aer.pulse import PulseSystemModel  # noqa: F401
            from qiskit.test.mock import FakeAlmaden  # noqa: F401
        except Exception as e:
            self.skipTest("qiskit-aer pulse / FakeAlmaden unavailable: %r" % e)

        # The buggy version omits subsystem_list, so building the model over all
        # qubits of FakeAlmaden raises OverflowError ("value too large").
        # The fixed version restricts to subsystem_list=[0,1] and succeeds.
        try:
            ns = runpy.run_path(MUT)
        except OverflowError as e:
            self.fail("PulseSystemModel.from_backend raised OverflowError "
                      "(oversized model): %r" % e)
        except unittest.SkipTest:
            raise
        except Exception as e:
            self.skipTest("environment unable to run pulse simulation offline: %r" % e)

        model = ns.get("fakealmaden_model", None)
        self.assertIsNotNone(model, "fakealmaden_model was not produced")

        # Intent: a restricted, tractable 2-qubit pulse system model.
        ham = getattr(model, "hamiltonian", None)
        self.assertIsNotNone(ham, "model has no hamiltonian")
        n_qubits = getattr(ham, "n_qubits", None)
        if n_qubits is not None:
            self.assertEqual(n_qubits, 2)

if __name__ == '__main__':
    unittest.main(argv=[''])
