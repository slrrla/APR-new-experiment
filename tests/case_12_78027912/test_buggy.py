import unittest

class TestBuggy(unittest.TestCase):
    def test_execute_removed(self):
        with self.assertRaises(Exception):
            from qiskit import execute

if __name__ == "__main__":
    unittest.main(argv=[''])
