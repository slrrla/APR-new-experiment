# intent: ad_hoc_data(...) should return test dataset usable as features/labels (not an ambiguous ndarray split); the fixed call unpacks 5 values with one_hot=False and include_sample_total=True
# bug_type: WRONG_OUTPUT
import os, runpy, unittest

try:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    from qiskit_machine_learning.datasets import ad_hoc_data  # noqa: F401
    _IMPORT_OK = True
    _IMPORT_ERR = None
except Exception as e:  # pragma: no cover
    _IMPORT_OK = False
    _IMPORT_ERR = repr(e)

CASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUT = os.environ.get("MUT", os.path.join(CASE_DIR, "fixed_2.py"))


def _run(path):
    return runpy.run_path(path)


class Test(unittest.TestCase):
    @unittest.skipUnless(_IMPORT_OK, "qiskit_machine_learning unavailable: %s" % _IMPORT_ERR)
    def test_intent(self):
        ns = _run(MUT)  # buggy version's mis-unpacking / array result is detectable here

        # Collect all ndarray values bound in the executed module namespace.
        arrays = [v for v in ns.values() if isinstance(v, np.ndarray)]

        # Fixed script binds train_features, train_labels, test_features, test_labels.
        # These must exist as separate feature/label arrays (one_hot=False -> 1-D labels).
        self.assertIn("train_features", ns, "train_features not produced")
        self.assertIn("train_labels", ns, "train_labels not produced")
        self.assertIn("test_features", ns, "test_features not produced")
        self.assertIn("test_labels", ns, "test_labels not produced")

        train_features = ns["train_features"]
        train_labels = ns["train_labels"]
        test_features = ns["test_features"]
        test_labels = ns["test_labels"]

        for a in (train_features, train_labels, test_features, test_labels):
            self.assertIsInstance(a, np.ndarray)

        feature_dim = 2
        training_size = 20
        test_size = 10

        # Feature arrays: shape (num_samples_total_over_classes, feature_dim).
        self.assertEqual(train_features.ndim, 2)
        self.assertEqual(test_features.ndim, 2)
        self.assertEqual(train_features.shape[1], feature_dim)
        self.assertEqual(test_features.shape[1], feature_dim)

        # Two classes -> total per split is size * 2.
        self.assertEqual(train_features.shape[0], training_size * 2)
        self.assertEqual(test_features.shape[0], test_size * 2)

        # one_hot=False -> 1-D integer labels aligned with features.
        self.assertEqual(train_labels.ndim, 1)
        self.assertEqual(test_labels.ndim, 1)
        self.assertEqual(train_labels.shape[0], train_features.shape[0])
        self.assertEqual(test_labels.shape[0], test_features.shape[0])
        self.assertEqual(set(np.unique(test_labels).tolist()), {0, 1})

        self.assertTrue(len(arrays) >= 5)


if __name__ == '__main__':
    unittest.main(argv=[''])
