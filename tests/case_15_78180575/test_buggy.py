import unittest

class TestBuggy(unittest.TestCase):
    def test_aer_import_issue(self):
        with self.assertRaises(Exception):
            from qiskit import Aer

if __name__ == "__main__":
    unittest.main(argv=[''])
