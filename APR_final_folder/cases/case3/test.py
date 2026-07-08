# intent: ProcessTomography must use a preparation basis with dual states (PauliPreparationBasis), so analysis runs without AttributeError
# bug_type: CRASH
import os, runpy, unittest

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_3.py"))


class Test(unittest.TestCase):
    def test_intent(self):
        try:
            import qiskit_experiments  # noqa: F401
            from qiskit.providers.aer import AerSimulator  # noqa: F401
            from qiskit.test.mock import FakeParis  # noqa: F401
        except Exception as e:
            self.skipTest(f"required dependencies unavailable: {e}")

        # The buggy version passes a PauliMeasurementBasis as the preparation
        # basis; that object has no ._mats, so the analysis step raises
        # AttributeError during block_for_results(). Running the script must
        # complete without that error on the fixed version.
        try:
            ns = runpy.run_path(MUT)
        except AttributeError as e:
            self.fail(f"analysis step failed with AttributeError (bug present): {e}")

        # Intended observable: a ProcessTomography object exists and produced
        # a non-empty set of circuits to run.
        tomos = [
            v for v in ns.values()
            if v.__class__.__name__ == "ProcessTomography"
        ]
        self.assertTrue(tomos, "no ProcessTomography instance produced")
        tomo = tomos[-1]
        self.assertGreater(len(tomo.circuits()), 0)

        # The preparation basis must expose the dual-state matrices used by the
        # linear-inversion fitter (this is exactly what the buggy basis lacked).
        prep_basis = getattr(tomo, "_prep_circ_basis", None)
        if prep_basis is None:
            prep_basis = getattr(tomo, "_preparation_basis", None)
        if prep_basis is not None:
            self.assertTrue(
                hasattr(prep_basis, "_mats"),
                "preparation basis lacks '_mats' required by tomography analysis",
            )


if __name__ == '__main__':
    unittest.main(argv=[''])
