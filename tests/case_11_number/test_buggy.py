import unittest

class TestBuggy(unittest.TestCase):
    def test_import_error(self):
        with self.assertRaises(Exception):
            from qiskit import Aer  # expected to fail in newer qiskit

if __name__ == "__main__":
    unittest.main(argv=[''])
